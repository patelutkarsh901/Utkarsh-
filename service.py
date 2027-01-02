import os, json, ssl, time, threading, urllib.request
from jnius import autoclass, PythonJavaClass, java_method

A = autoclass
service = A('org.kivy.android.PythonService').mService
context = service.getApplicationContext()
Intent = A('android.content.Intent')
SR = A('android.speech.SpeechRecognizer')
RI = A('android.speech.RecognizerIntent')
TTS = A('android.speech.tts.TextToSpeech')
Locale = A('java.util.Locale')
HashMap = A('java.util.HashMap')
Settings = A('android.provider.Settings')
BASE = str(context.getFilesDir().getAbsolutePath())
THEMES = {"Blue": 0x2E7DFF, "Cyan": 0x00E5FF, "Iron Man": 0xE53935, "Gold": 0xFFC107}
handler = A('android.os.Handler')(A('android.os.Looper').getMainLooper())
state = {"busy": False, "listening": False}
keep, obj = [], {}

def read(name):
    try:
        with open(os.path.join(BASE, name)) as f:
            return f.read().strip()
    except Exception:
        return ""

def prefs():
    try:
        return json.loads(read("settings.json"))
    except Exception:
        return {}

class Task(PythonJavaClass):
    __javainterfaces__ = ['java/lang/Runnable']
    __javacontext__ = 'app'
    def __init__(self, fn):
        super().__init__()
        self.fn = fn
    @java_method('()V')
    def run(self):
        try:
            self.fn()
        except Exception as e:
            print("Task error:", e)
        keep.remove(self)

def on_main(fn, delay=0):
    task = Task(fn)
    keep.append(task)
    handler.postDelayed(task, delay)

def show_arc():
    if "arc" in obj or not Settings.canDrawOverlays(context):
        return
    view = A('android.widget.TextView')(context)
    view.setText("◎")
    view.setTextSize(34.0)
    view.setGravity(17)
    rgb = THEMES.get(prefs().get("theme"), THEMES["Blue"])
    view.setTextColor(rgb - 0x1000000)
    shape = A('android.graphics.drawable.GradientDrawable')()
    shape.setShape(1)
    shape.setColor(-16119260)
    shape.setStroke(8, rgb - 0x1000000)
    view.setBackground(shape)
    Params = A('android.view.WindowManager$LayoutParams')
    version = A('android.os.Build$VERSION').SDK_INT
    params = Params(180, 180, 2038 if version >= 26 else 2002, 8, -3)
    params.gravity = 21
    context.getSystemService("window").addView(view, params)
    obj["arc"] = view

def hide_arc():
    if "arc" in obj:
        context.getSystemService("window").removeView(obj.pop("arc"))

def listen():
    if state["busy"] or state["listening"] or os.path.exists(os.path.join(BASE, "fg.flag")):
        return
    intent = Intent(RI.ACTION_RECOGNIZE_SPEECH)
    intent.putExtra(RI.EXTRA_LANGUAGE_MODEL, RI.LANGUAGE_MODEL_FREE_FORM)
    intent.putExtra(RI.EXTRA_LANGUAGE, "en-IN")
    state["listening"] = True
    obj["rec"].startListening(intent)

def ask(prompt, model="gemini-3.8-flash"):
    try:
        import certifi
        body = json.dumps({
            "system_instruction": {"parts": [{"text": "You are JARVIS. Reply in one or two short "
                "sentences without markdown, in the user's language. Use Devanagari for Hindi."}]},
            "contents": [{"role": "user", "parts": [{"text": prompt}]}]}).encode()
        req = urllib.request.Request(
            "https://generativelanguage.googleapis.com/v1beta/models/" + model + ":generateContent",
            data=body, headers={"Content-Type": "application/json", "x-goog-api-key": read("api_key.txt")})
        ssl_context = ssl.create_default_context(cafile=certifi.where())
        with urllib.request.urlopen(req, timeout=30, context=ssl_context) as res:
            parts = json.load(res)["candidates"][0]["content"]["parts"]
        return "".join(p.get("text", "") for p in parts).replace("*", "")
    except Exception as e:
        if getattr(e, "code", None) == 503 and model.endswith("3.8-flash"):
            return ask(prompt, "gemini-3.5-flash-lite")
        print("Gemini error:", e)
        return "I am unable to connect right now."

def speak(text):
    def go():
        hindi = any('\u0900' <= c <= '\u097f' for c in text)
        obj["tts"].setLanguage(Locale("hi" if hindi else "en", "IN"))
        obj["tts"].setSpeechRate(float(prefs().get("rate", 1.0)))
        params = HashMap()
        params.put("utteranceId", "bg")
        obj["tts"].speak(text, TTS.QUEUE_FLUSH, params)
    on_main(go)
    time.sleep(1.5)
    while obj["tts"].isSpeaking():
        time.sleep(0.3)

def handle(text):
    try:
        command = text.replace("hey jarvis", "").replace("jarvis", "").strip()
        speak(ask(command) if command else "Yes, Sir?")
    finally:
        state["busy"] = False
        on_main(listen, 300)

class Listener(PythonJavaClass):
    __javainterfaces__ = ['android/speech/RecognitionListener']
    __javacontext__ = 'app'
    @java_method('(Landroid/os/Bundle;)V')
    def onReadyForSpeech(self, p): pass
    @java_method('()V')
    def onBeginningOfSpeech(self): pass
    @java_method('(F)V')
    def onRmsChanged(self, v): pass
    @java_method('([B)V')
    def onBufferReceived(self, b): pass
    @java_method('()V')
    def onEndOfSpeech(self): pass
    @java_method('(I)V')
    def onError(self, error):
        state["listening"] = False
        on_main(listen, 2000 if error == 8 else 500)
    @java_method('(Landroid/os/Bundle;)V')
    def onResults(self, results):
        state["listening"] = False
        found = results.getStringArrayList(SR.RESULTS_RECOGNITION)
        text = str(found.get(0)).lower() if found and found.size() else ""
        if text and ("jarvis" in text or not prefs().get("wake", True)):
            state["busy"] = True
            threading.Thread(target=handle, args=(text,), daemon=True).start()
        else:
            on_main(listen, 300)
    @java_method('(Landroid/os/Bundle;)V')
    def onPartialResults(self, p): pass
    @java_method('(ILandroid/os/Bundle;)V')
    def onEvent(self, t, p): pass

def start():
    obj["tts"] = TTS(context, None)
    obj["listener"] = Listener()
    obj["rec"] = SR.createSpeechRecognizer(context)
    obj["rec"].setRecognitionListener(obj["listener"])

def watch():
    front = os.path.exists(os.path.join(BASE, "fg.flag"))
    if front:
        hide_arc()
        if state["listening"]:
            obj["rec"].cancel()
            state["listening"] = False
    else:
        show_arc()
        listen()

wake_lock = context.getSystemService("power").newWakeLock(1, "Jarvis:WakeLock")
wake_lock.acquire()
on_main(start)
time.sleep(1.5)
while True:
    on_main(watch)
    time.sleep(1)
