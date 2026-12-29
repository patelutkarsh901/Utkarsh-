import state
import threading
import datetime
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.clock import Clock
from kivy.utils import platform
from google import genai
from google.genai import types

API_KEY = "Ab8RN6Ih5TJ1YzFtPmv21Fo2kos7TiW6kOIhgA6F5-3nvL0yZg"

if platform == 'android':
    from jnius import autoclass, PythonJavaClass, java_method
    from android.permissions import request_permissions, Permission
    from android.runnable import run_on_ui_thread

    PythonActivity = autoclass('org.kivy.android.PythonActivity')
    Context = autoclass('android.content.Context')
    Intent = autoclass('android.content.Intent')
    Uri = autoclass('android.net.Uri')
    SpeechRecognizer = autoclass('android.speech.SpeechRecognizer')
    RecognizerIntent = autoclass('android.speech.RecognizerIntent')
    TextToSpeech = autoclass('android.speech.tts.TextToSpeech')
    HashMap = autoclass('java.util.HashMap')
    BatteryManager = autoclass('android.os.BatteryManager')
    ContactsContract_Phones = autoclass('android.provider.ContactsContract$CommonDataKinds$Phone')

    class SpeechListener(PythonJavaClass):
        __javainterfaces__ = ['android/speech/RecognitionListener']
        __javacontext__ = 'app'

        def __init__(self, app):
            super().__init__()
            self.app = app

        @java_method('(Landroid/os/Bundle;)V')
        def onReadyForSpeech(self, params):
            state = "ACTIVE (SPEAK NOW)" if self.app.is_awake else "STANDBY (SAY 'JARVIS')"
            Clock.schedule_once(lambda dt: self.app.update_status(f"STATUS: {state}"))

        @java_method('()V')
        def onBeginningOfSpeech(self):
            Clock.schedule_once(lambda dt: self.app.update_status("STATUS: LISTENING..."))

        @java_method('(F)V')
        def onRmsChanged(self, rmsdB):
            pass

        @java_method('([B)V')
        def onBufferReceived(self, buffer):
            pass

        @java_method('()V')
        def onEndOfSpeech(self):
            Clock.schedule_once(lambda dt: self.app.update_status("STATUS: PROCESSING..."))

        @java_method('(I)V')
        def onError(self, error):
            if self.app.is_active:
                Clock.schedule_once(lambda dt: self.app.listen_again(), 0.4)

        @java_method('(Landroid/os/Bundle;)V')
        def onResults(self, results):
            matches = results.getStringArrayList(SpeechRecognizer.RESULTS_RECOGNITION)
            if matches and matches.size() > 0:
                spoken_text = matches.get(0)
                Clock.schedule_once(lambda dt: self.app.process_speech(spoken_text))
            elif self.app.is_active:
                Clock.schedule_once(lambda dt: self.app.listen_again(), 0.4)

        @java_method('(Landroid/os/Bundle;)V')
        def onPartialResults(self, partialResults):
            pass

        @java_method('(ILandroid/os/Bundle;)V')
        def onEvent(self, eventType, params):
            pass

    class TTSListener(PythonJavaClass):
        __javainterfaces__ = ['android/speech/tts/UtteranceProgressListener']
        __javacontext__ = 'app'

        def __init__(self, app):
            super().__init__()
            self.app = app

        @java_method('(Ljava/lang/String;)V')
        def onStart(self, utteranceId):
            Clock.schedule_once(lambda dt: self.app.update_status("STATUS: SPEAKING..."))

        @java_method('(Ljava/lang/String;)V')
        def onDone(self, utteranceId):
            if self.app.is_active:
                Clock.schedule_once(lambda dt: self.app.listen_again(), 0.3)

        @java_method('(Ljava/lang/String;)V')
        def onError(self, utteranceId):
            if self.app.is_active:
                Clock.schedule_once(lambda dt: self.app.listen_again(), 0.3)


class JarvisApp(App):
    def build(self):
        self.title = "J.A.R.V.I.S."
        self.is_active = False
        self.is_awake = False

        self.client = genai.Client(api_key=API_KEY)
        self.chat = self.client.chats.create(
            model="gemini-2.5-flash",
            config=types.GenerateContentConfig(
                system_instruction="You are J.A.R.V.I.S., a smart, witty hands-free AI assistant. Keep every response concise (1 to 3 sentences) with zero markdown symbols."
            )
        )

        layout = BoxLayout(orientation='vertical', padding=20, spacing=15)

        self.status_label = Label(
            text="STATUS: OFFLINE",
            size_hint=(1, 0.1),
            font_size='18sp',
            bold=True,
            color=(0.2, 0.8, 1, 1)
        )
        layout.add_widget(self.status_label)

        self.scroll = ScrollView(size_hint=(1, 0.75))
        self.chat_history = Label(
            text="[b]J.A.R.V.I.S.:[/b] Systems offline. Tap START JARVIS to begin.\n\n",
            markup=True,
            size_hint_y=None,
            halign='left',
            valign='top'
        )
        self.chat_history.bind(texture_size=self.chat_history.setter('size'))
        self.chat_history.bind(width=lambda *x: self.chat_history.setter('text_size')(self.chat_history, (self.chat_history.width, None)))
        self.scroll.add_widget(self.chat_history)
        layout.add_widget(self.scroll)

        self.toggle_btn = Button(
            text="START JARVIS",
            size_hint=(1, 0.15),
            background_color=(0.1, 0.7, 0.3, 1),
            font_size='18sp',
            bold=True
        )
        self.toggle_btn.bind(on_press=self.toggle_jarvis)
        layout.add_widget(self.toggle_btn)

        if platform == 'android':
            request_permissions([
                Permission.RECORD_AUDIO,
                Permission.INTERNET,
                Permission.CAMERA,
                Permission.CALL_PHONE,
                Permission.READ_CONTACTS
            ])
            self.init_android_systems()

        return layout

    @run_on_ui_thread
    def init_android_systems(self):
        context = PythonActivity.mActivity
        self.recognizer = SpeechRecognizer.createSpeechRecognizer(context)
        self.speech_listener = SpeechListener(self)
        self.recognizer.setRecognitionListener(self.speech_listener)

        self.speech_intent = Intent(RecognizerIntent.ACTION_RECOGNIZE_SPEECH)
        self.speech_intent.putExtra(RecognizerIntent.EXTRA_LANGUAGE_MODEL, RecognizerIntent.LANGUAGE_MODEL_FREE_FORM)
        self.speech_intent.putExtra(RecognizerIntent.EXTRA_CALLING_PACKAGE, context.getPackageName())

        self.tts = TextToSpeech(context, None)
        self.tts_listener = TTSListener(self)
        self.tts.setOnUtteranceProgressListener(self.tts_listener)

        self.camera_manager = context.getSystemService(Context.CAMERA_SERVICE)
        self.camera_id = self.camera_manager.getCameraIdList()[0]

    def toggle_jarvis(self, instance):
        if platform != 'android':
            self.append_chat("[i]Android hardware features run in the compiled APK.[/i]\n\n")
            return

        if not self.is_active:
            self.is_active = True
            self.is_awake = True
            self.toggle_btn.text = "SHUT DOWN"
            self.toggle_btn.background_color = (0.9, 0.2, 0.2, 1)
            self.respond("Systems online. How can I help, Sir?")
        else:
            self.is_active = False
            self.is_awake = False
            self.toggle_btn.text = "START JARVIS"
            self.toggle_btn.background_color = (0.1, 0.7, 0.3, 1)
            self.update_status("STATUS: OFFLINE")
            self.stop_audio()

    @run_on_ui_thread
    def stop_audio(self):
        if hasattr(self, 'recognizer'):
            self.recognizer.cancel()
        if hasattr(self, 'tts'):
            self.tts.stop()

    @run_on_ui_thread
    def listen_again(self):
        if self.is_active and hasattr(self, 'recognizer'):
            self.recognizer.startListening(self.speech_intent)

    def process_speech(self, text):
        lower = text.lower().strip()

        if not self.is_awake:
            if "jarvis" in lower:
                self.is_awake = True
                command = lower.replace("hey jarvis", "").replace("jarvis", "").strip()
                if not command:
                    self.append_chat("[b]You:[/b] Jarvis\n")
                    self.respond("Yes, Sir?")
                    return
                text = command
                lower = command.lower()
            else:
                self.listen_again()
                return

        self.append_chat(f"[b]You:[/b] {text}\n")

        if any(w in lower for w in ["go to sleep", "standby", "stop listening"]):
            self.is_awake = False
            self.respond("Going into standby. Say Jarvis whenever you need me.")
            return

        if self.execute_device_command(lower):
            return

        self.update_status("STATUS: THINKING...")
        threading.Thread(target=self.ask_gemini, args=(text,), daemon=True).start()

    def execute_device_command(self, cmd):
        context = PythonActivity.mActivity

        if "flashlight on" in cmd or "torch on" in cmd:
            self.set_flashlight(True)
            self.respond("Flashlight turned on.")
            return True
        if "flashlight off" in cmd or "torch off" in cmd:
            self.set_flashlight(False)
            self.respond("Flashlight turned off.")
            return True

        if "battery" in cmd:
            bm = context.getSystemService(Context.BATTERY_SERVICE)
            level = bm.getIntProperty(BatteryManager.BATTERY_PROPERTY_CAPACITY)
            self.respond(f"Battery is currently at {level} percent.")
            return True

        if "what time" in cmd or "current time" in cmd:
            now = datetime.datetime.now().strftime("%I:%M %p")
            self.respond(f"The time is {now}.")
            return True

        apps = {
            "youtube": "com.google.android.youtube",
            "whatsapp": "com.whatsapp",
            "chrome": "com.android.chrome",
            "instagram": "com.instagram.android",
            "maps": "com.google.android.apps.maps",
            "camera": "com.android.camera",
            "settings": "android.settings.SETTINGS"
             }
        if cmd.startswith("open "):
           target = cmd.replace("open ", "").strip()
        if target == "settings":
           context.startActivity(Intent("android.settings.SETTINGS"))
           self.respond("Opening Settings.")
           return True
        for name, pkg in apps.items():
        if name in target:
          launch_intent = context.getPackageManager().getLaunchIntentForPackage(pkg)
        if launch_intent:
           context.startActivity(launch_intent)
           self.respond(f"Opening {name}.")
        else:
           self.respond(f"{name} is not installed.")
           return True
        if cmd.startswith("call "):
           target = cmd.replace("call ", "").strip()
           digits = "".join(filter(str.isdigit, target))
           number = digits if len(digits) >= 3 else self.find_contact_number(target)
       if number:
          call_intent = Intent(Intent.ACTION_CALL)
          call_intent.setData(Uri.parse(f"tel:{number}"))
          context.startActivity(call_intent)
          self.respond(f"Calling {target}.")
       else:
          self.respond(f"I could not find {target} in your contacts.")
          return True
          return False
def find_contact_number(self, name):
try:
    resolver = PythonActivity.mActivity.getContentResolver()
    cursor = resolver.query(ContactsContract_Phones.CONTENT_URI, None, None, None, None)
if cursor:
      name_idx = cursor.getColumnIndex(ContactsContract_Phones.DISPLAY_NAME)
      num_idx = cursor.getColumnIndex(ContactsContract_Phones.NUMBER)
while cursor.moveToNext():
   c_name = cursor.getString(name_idx)
if c_name and name in c_name.lower():
   number = cursor.getString(num_idx)
   cursor.close()
return number
  cursor.close()
except Exception:
pass
return None
@run_on_ui_thread
def set_flashlight(self, state):
   try:
      self.camera_manager.setTorchMode(self.camera_id, state)
except Exception as e:
   self.append_chat(f"[i]Torch error: {str(e)}[/i]\n")
def ask_gemini(self, prompt):
  try:
    response = self.chat.send_message(prompt)
    reply = response.text.replace("*", "").strip()
except Exception:
    reply = "I am unable to connect to the network right now."
    Clock.schedule_once(lambda dt: self.respond(reply))
def respond(self, reply):
    self.append_chat(f"[b]J.A.R.V.I.S.:[/b] {reply}\n\n")
    self.speak(reply)
  @run_on_ui_thread
def speak(self, text):
  if hasattr(self, 'tts'):
    params = HashMap()
    params.put("utteranceId", "jarvis_msg")
    self.tts.speak(text, TextToSpeech.QUEUE_FLUSH, params)
def update_status(self, status):
   self.status_label.text = status
def append_chat(self, text):
   self.chat_history.text += text
   self.scroll.scroll_y = 0
if name == "main":
JarvisApp().run()
