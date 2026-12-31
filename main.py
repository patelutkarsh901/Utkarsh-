import os
import json
from dictionary.doc import extract_words
import datetime
import threading
import urllib.request
import urllib.error
from kivy.app import App
from kivy.core.window import Window
from kivy.uix.anchorlayout import AnchorLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.popup import Popup
from kivy.uix.scrollview import ScrollView
from kivy.clock import Clock
from kivy.utils import platform

from kivy.config import Config

SECTION = "JARVIS"
KEY_NAME = "API_KEY"

from threading import Event
from kivy.clock import Clock
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput

# ... बाकी कोड के बाद ...

def load_api_key():
    # Config से सेव की गई की चेक करें
    saved_key = Config.get(SECTION, KEY_NAME, fallback=None)
    if saved_key:
        return saved_key

    # की न मिलने पर पॉपअप के ज़रिए यूज़र से इनपुट लें
    api_wait_event = Event()
    entered_key = {}

    def on_btn_press(instance, text_input):
        value = text_input.text.strip()
        if value:
            # की को कॉन्फ़िग में सेव करें
            Config.set(SECTION, KEY_NAME, value)
            Config.write()
            enterd_key['key'] = value
            popup.dismiss()
            api_wait_event.set()

    def create_and_open_popup(dt):
        content = BoxLayout(orientation='vertical', padding=10, spacing=10)

        label = Label(text="Gemini API Key नहीं मिली। कृपया नीचे दर्ज करें:")
        content.add_widget(label)

        text_input = TextInput(hint_text="API Key यहाँ पेस्ट करें", multiline=False)
        content.add_widget(text_input)

        submit_btn = Button(text="Save Key", size_hint_y=None, height=50)
        submit_btn.bind(on_press=lambda instance: on_btn_press(instance, text_input))
        content.add_widget(submit_btn)

        nonlocal popup
        popup = Popup(title="API Key Configuration", content=content, size_hint=(0.9, 0.45), auto_dismiss=False)
        popup.open()

    # UI थ्रेड पर पॉपअप ओपन करें
    Clock.schedule_once(create_and_open_popup)

    # यूज़र के इनपुट देने का इंतज़ार करें
    api_wait_event.wait()

    return entered_key['key']
    
api_key = load_api_key()
from features.orb import Orb

MODEL = "gemini-3.5-flash-lite"
SYSTEM_PROMPT = ("You are J.A.R.V.I.S., a smart, witty hands-free AI assistant. "
                 "Keep every response concise (1 to 3 sentences) with zero markdown symbols. "
                 "Always respond in the user's language.")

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
    Phone = autoclass('android.provider.ContactsContract$CommonDataKinds$Phone')

    class SpeechListener(PythonJavaClass):
        __javainterfaces__ = ['android/speech/RecognitionListener']
        __javacontext__ = 'app'

        def __init__(self, app):
            super().__init__()
            self.app = app

        def status(self, text):
            Clock.schedule_once(lambda dt: self.app.update_status(text))

        def retry(self):
            if self.app.is_active:
                Clock.schedule_once(lambda dt: self.app.listen_again(), 0.4)

        @java_method('(Landroid/os/Bundle;)V')
        def onReadyForSpeech(self, params):
            mode = "ACTIVE (SPEAK NOW)" if self.app.is_awake else "STANDBY (SAY 'JARVIS')"
            self.status(f"STATUS: {mode}")

        @java_method('()V')
        def onBeginningOfSpeech(self):
            self.status("STATUS: LISTENING...")

        @java_method('(F)V')
        def onRmsChanged(self, rmsdB):
            pass

        @java_method('([B)V')
        def onBufferReceived(self, buffer):
            pass

        @java_method('()V')
        def onEndOfSpeech(self):
            self.status("STATUS: PROCESSING...")

        @java_method('(I)V')
        def onError(self, error):
            self.retry()

        @java_method('(Landroid/os/Bundle;)V')
        def onResults(self, results):
            matches = results.getStringArrayList(SpeechRecognizer.RESULTS_RECOGNITION)
            if matches and matches.size() > 0:
                spoken = matches.get(0)
                Clock.schedule_once(lambda dt: self.app.process_speech(spoken))
            else:
                self.retry()

        @java_method('(Landroid/os/Bundle;)V')
        def onPartialResults(self, partialResults):
            pass

        @java_method('(ILandroid/os/Bundle;)V')
        def onEvent(self, eventType, params):
            pass

    class TTSListener(PythonJavaClass):
        __javainterfaces__ = ['android/speech/tts/TextToSpeech$OnUtteranceCompletedListener']
        __javacontext__ = 'app'

        def __init__(self, app):
            super().__init__()
            self.app = app

        @java_method('(Ljava/lang/String;)V')
        def onUtteranceCompleted(self, utteranceId):
            if self.app.is_active:
                Clock.schedule_once(lambda dt: self.app.listen_again(), 0.3)
else:
    def run_on_ui_thread(func):
        return func


class JarvisApp(App):
    def build(self):
        self.title = "J.A.R.V.I.S."
        self.is_active = False
        self.is_awake = False
        self.history = []
        Window.clearcolor = (0.015, 0.025, 0.07, 1)

        layout = BoxLayout(orientation='vertical', padding=20, spacing=12)

        self.status_label = Label(text="STATUS: OFFLINE", size_hint=(1, 0.07),
                                  font_size='15sp', bold=True,
                                  color=(0.45, 0.85, 1, 1))
        layout.add_widget(self.status_label)

        anchor = AnchorLayout(anchor_x='center', anchor_y='center', size_hint=(1, 0.65))
        self.orb = Orb(size_hint=(1, 1))
        anchor.add_widget(self.orb)
        layout.add_widget(anchor)

        self.chat_history = Label(
            text="[b]J.A.R.V.I.S.:[/b] Systems offline. Tap START JARVIS to begin.\n\n",
            markup=True, size_hint_y=None, halign='left', valign='top',
            color=(0.85, 0.92, 1, 1), font_size='15sp')
        self.chat_history.bind(
            width=lambda label, width: setattr(label, 'text_size', (width, None)),
            texture_size=lambda label, size: setattr(label, 'height', size[1]))
        self.scroll = ScrollView()
        self.scroll.add_widget(self.chat_history)
        self.history_popup = Popup(title='Chat History', content=self.scroll,
                                   size_hint=(0.9, 0.7))

        self.history_btn = Button(text="CHAT HISTORY", size_hint=(1, 0.08),
                                  background_normal='',
                                  background_color=(0.08, 0.2, 0.35, 1),
                                  font_size='15sp')
        self.history_btn.bind(on_release=lambda x: self.history_popup.open())
        layout.add_widget(self.history_btn)

        self.toggle_btn = Button(text="START JARVIS", size_hint=(1, 0.12),
                                 background_normal='',
                                 background_color=(0.05, 0.45, 0.35, 1),
                                 font_size='17sp', bold=True)
        self.toggle_btn.bind(on_press=self.toggle_jarvis)
        layout.add_widget(self.toggle_btn)

        if platform == 'android':
            request_permissions([Permission.RECORD_AUDIO, Permission.CAMERA,
                                 Permission.CALL_PHONE, Permission.READ_CONTACTS])
            self.init_android_systems()

        return layout

    @run_on_ui_thread
    def init_android_systems(self):
        context = PythonActivity.mActivity
        self.recognizer = SpeechRecognizer.createSpeechRecognizer(context)
        self.speech_listener = SpeechListener(self)
        self.recognizer.setRecognitionListener(self.speech_listener)

        self.speech_intent = Intent(RecognizerIntent.ACTION_RECOGNIZE_SPEECH)
        self.speech_intent.putExtra(RecognizerIntent.EXTRA_LANGUAGE_MODEL,
                                    RecognizerIntent.LANGUAGE_MODEL_FREE_FORM)
        self.speech_intent.putExtra(RecognizerIntent.EXTRA_CALLING_PACKAGE,
                                    context.getPackageName())

        self.tts = TextToSpeech(context, None)
        self.tts_listener = TTSListener(self)
        self.camera_manager = context.getSystemService(Context.CAMERA_SERVICE)
        self.camera_id = self.camera_manager.getCameraIdList()[0]

    def toggle_jarvis(self, instance):
        if platform != 'android':
            self.append_chat("[i]Android features run only in the APK.[/i]\n\n")
            return

        if not self.is_active:
            self.is_active = True
            self.is_awake = True
            self.toggle_btn.text = "SHUT DOWN"
            self.toggle_btn.background_color = (0.55, 0.1, 0.12, 1)
            self.respond("Hello Sir, I am online now. How can I help you?")
        else:
            self.is_active = False
            self.is_awake = False
            self.toggle_btn.text = "START JARVIS"
            self.toggle_btn.background_color = (0.05, 0.45, 0.35, 1)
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
        if not self.is_active:
            return
        lower = text.lower().strip()

        if not self.is_awake:
            if "jarvis" not in lower:
                self.listen_again()
                return
            self.is_awake = True
            lower = lower.replace("hey jarvis", "").replace("jarvis", "").strip()
            if not lower:
                self.append_chat("[b]You:[/b] Jarvis\n")
                self.respond("Yes, Sir?")
                return
            text = lower

        self.append_chat(f"[b]You:[/b] {text}\n")

        if any(w in lower for w in ["go to sleep", "standby", "stop listening"]):
            self.is_awake = False
            self.respond("Going into standby. Say Jarvis whenever you need me.")
            return

        try:
            if self.close_target(lower):
                return
            if self.execute_device_command(lower):
                return
        except Exception as e:
            print("Command error:", e)
            self.respond(f"Sorry Sir, I could not do that. {e}")
            return

        self.update_status("STATUS: THINKING...")
        threading.Thread(target=self.ask_gemini, args=(text,), daemon=True).start()

    def open_target(self, cmd):
        if cmd.startswith("open "):
            return cmd[5:].strip()
        for tail in (" kholo", " khol do", " kholna", " chalu karo"):
            if cmd.endswith(tail):
                return cmd[:-len(tail)].strip()
        return None

    def close_target(self, cmd):
        if cmd in ("close", "band karo", "close app", "app band karo"):
            PythonActivity.mActivity.moveTaskToBack(True)
            self.respond("App band ho gaya.")
            return True
        return False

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

        if "what time" in cmd or "current time" in cmd or "time batao" in cmd:
            now = datetime.datetime.now().strftime("%I:%M %p")
            self.respond(f"The time is {now}.")
            return True

        target = self.open_target(cmd)
        if target:
            if "settings" in target:
                context.startActivity(Intent("android.settings.SETTINGS"))
                self.respond("Opening Settings.")
                return True
            if "camera" in target:
                context.startActivity(Intent("android.media.action.STILL_IMAGE_CAMERA"))
                self.respond("Opening camera.")
                return True
            pm = context.getPackageManager()
            apps = pm.getInstalledApplications(0)
            for i in range(apps.size()):
                info = apps.get(i)
                label = str(pm.getApplicationLabel(info)).lower()
                if target in label:
                    intent = pm.getLaunchIntentForPackage(info.packageName)
                    if intent:
                        context.startActivity(intent)
                        self.respond(f"Opening {target}.")
                        return True
            self.respond(f"I could not find {target} on your phone.")
            return True

        if cmd.startswith("call "):
            target = cmd[5:].strip()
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
        if not name:
            return None
        try:
            resolver = PythonActivity.mActivity.getContentResolver()
            cursor = resolver.query(Phone.CONTENT_URI, None, None, None, None)
            if not cursor:
                return None
            name_idx = cursor.getColumnIndex("display_name")
            num_idx = cursor.getColumnIndex("data1")
            exact, partial = None, None
            while cursor.moveToNext():
                c_name = (cursor.getString(name_idx) or "").lower()
                if c_name == name:
                    exact = cursor.getString(num_idx)
                    break
                if partial is None and name in c_name:
                    partial = cursor.getString(num_idx)
            cursor.close()
            return exact or partial
        except Exception as e:
            print("Contacts error:", e)
            return None

    @run_on_ui_thread
    def set_flashlight(self, enabled):
        try:
            self.camera_manager.setTorchMode(self.camera_id, enabled)
        except Exception as e:
            message = f"[i]Torch error: {e}[/i]\n"
            Clock.schedule_once(lambda dt: self.append_chat(message))

    def ask_gemini(self, prompt):
        try:
            key = (API_KEY or "").strip()
            if not key:
                raise ValueError("API key missing")
            import ssl
            import certifi
            contents = self.history + [{"role": "user", "parts": [{"text": prompt}]}]
            body = json.dumps({
                "system_instruction": {"parts": [{"text": SYSTEM_PROMPT}]},
                "contents": contents,
            }).encode()
            request = urllib.request.Request(
                "https://generativelanguage.googleapis.com/v1beta/models/"
                f"{MODEL}:generateContent",
                data=body,
                headers={"Content-Type": "application/json", "x-goog-api-key": key})
            context = ssl.create_default_context(cafile=certifi.where())
            with urllib.request.urlopen(request, timeout=30, context=context) as response:
                data = json.load(response)
            parts = data["candidates"][0]["content"]["parts"]
            reply = "".join(p.get("text", "") for p in parts).replace("*", "").strip()
            self.history = (contents + [{"role": "model", "parts": [{"text": reply}]}])[-20:]
        except urllib.error.HTTPError as e:
            detail = ""
            try:
                detail = json.loads(e.read().decode())["error"]["message"][:160]
            except Exception:
                pass
            print("Gemini HTTP error:", e.code, detail)
            reply = f"Network error {e.code}. {detail}"
        except Exception as e:
            print("Gemini error:", e)
            reply = f"I am unable to connect right now. Error: {e}"
        Clock.schedule_once(lambda dt: self.respond(reply))

    def respond(self, reply):
        self.append_chat(f"[b]J.A.R.V.I.S.:[/b] {reply}\n\n")
        self.update_status("STATUS: SPEAKING...")
        self.speak(reply)

    @run_on_ui_thread
    def speak(self, text):
        if hasattr(self, 'tts'):
            self.tts.setOnUtteranceCompletedListener(self.tts_listener)
            params = HashMap()
            params.put("utteranceId", "jarvis_msg")
            self.tts.speak(text, TextToSpeech.QUEUE_FLUSH, params)

    def update_status(self, status):
        self.status_label.text = status
        if "SPEAKING" in status:
            self.orb.set_state("speaking")
        elif "THINKING" in status or "PROCESSING" in status:
            self.orb.set_state("thinking")
        elif "LISTENING" in status or "ACTIVE" in status:
            self.orb.set_state("listening")
        else:
            self.orb.set_state("idle")

    def append_chat(self, text):
        self.chat_history.text += text
        self.scroll.scroll_y = 0


if __name__ == "__main__":
    JarvisApp().run()
