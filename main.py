import os
import json
import datetime
import threading
import urllib.request
import urllib.error
from kivy.app import App
from kivy.core.window import Window
from kivy.metrics import dp
from kivy.uix.anchorlayout import AnchorLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.popup import Popup
from kivy.uix.scrollview import ScrollView
from kivy.uix.textinput import TextInput
from kivy.clock import Clock
from kivy.graphics import Color, Line, Rectangle, RoundedRectangle
import math
from kivy.utils import platform
from features.orb import Orb

try:
    from dictionary.doc import HINDI_TO_ENGLISH, ENGLISH_TO_HINDI
except Exception as e:
    print("Dictionary load error:", e)
    HINDI_TO_ENGLISH = {}
    ENGLISH_TO_HINDI = {}

try:
    from config import API_KEY
except ImportError:
    API_KEY = ""

class IconButton(Button):
    def __init__(self, icon="mic", **kwargs):
        kwargs.setdefault("background_normal", "")
        super().__init__(**kwargs)
        self.icon = icon
        self.bind(pos=self.redraw, size=self.redraw)
        self.redraw()

    def set_icon(self, icon):
        self.icon = icon
        self.redraw()

    def redraw(self, *args):
        self.canvas.after.clear()
        cx, cy = self.center
        s = min(self.width, self.height) * 0.5
        with self.canvas.after:
            Color(1, 1, 1, 1)
            if self.icon == "mic":
                RoundedRectangle(pos=(cx - s * 0.18, cy - s * 0.05),
                                 size=(s * 0.36, s * 0.6), radius=[s * 0.18])
                Line(ellipse=(cx - s * 0.32, cy - s * 0.22, s * 0.64, s * 0.64, 90, 270),
                     width=dp(1.5))
                Line(points=[cx, cy - s * 0.22, cx, cy - s * 0.5], width=dp(1.5))
                Line(points=[cx - s * 0.2, cy - s * 0.5, cx + s * 0.2, cy - s * 0.5],
                     width=dp(1.5))
            elif self.icon == "stop":
                Rectangle(pos=(cx - s * 0.3, cy - s * 0.3), size=(s * 0.6, s * 0.6))
            elif self.icon == "gear":
                r = s * 0.45
                Line(circle=(cx, cy, r), width=dp(2.5))
                Line(circle=(cx, cy, r * 0.4), width=dp(1.5))
                for i in range(8):
                    a = math.radians(i * 45)
                    Line(points=[cx + math.cos(a) * r, cy + math.sin(a) * r,
                                 cx + math.cos(a) * r * 1.4, cy + math.sin(a) * r * 1.4],
                         width=dp(3))
            elif self.icon == "list":
                for i in (-1, 0, 1):
                    y = cy + i * s * 0.45
                    Line(points=[cx - s * 0.2, y, cx + s * 0.6, y], width=dp(2))
                    Rectangle(pos=(cx - s * 0.6, y - s * 0.07), size=(s * 0.14, s * 0.14))


MODEL = "gemini-3.5-flash-lite"
SYSTEM_PROMPT = ("You are Madav, a smart, witty hands-free AI assistant with the wishdom and playful of Krishna. "
                 "Keep every response concise with zero markdown symbols. "
                 "Always respond in the user's language. "
                 "Only help with safe and legal tasks. Clearly refuse any unethical, "
                 "harmful or wrong request.")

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
        self.api_key = (API_KEY or "").strip() or self.load_saved_key()
        Window.clearcolor = (0.015, 0.025, 0.07, 1)

        layout = BoxLayout(orientation='vertical', padding=20, spacing=12)

        top_bar = BoxLayout(orientation='horizontal', size_hint=(1, None), height=dp(44))
        self.status_label = Label(text="STATUS: OFFLINE",
                                  font_size='15sp', bold=True,
                                  color=(0.45, 0.85, 1, 1))
        top_bar.add_widget(self.status_label)
        settings_btn = IconButton(icon="gear", size_hint=(None, 1), width=dp(60),
                              background_normal='',
                              background_color=(0.08, 0.2, 0.35, 1),
                              font_size='14sp')
        settings_btn.bind(on_release=lambda x: self.ask_key_popup())
        top_bar.add_widget(settings_btn)
        layout.add_widget(top_bar)

        anchor = AnchorLayout(anchor_x='center', anchor_y='center', size_hint=(1, 1))
        self.orb = Orb(size_hint=(1, 1))
        anchor.add_widget(self.orb)
        layout.add_widget(anchor)

        self.chat_history = Label(
            text="[b]J.A.R.V.I.S.:[/b] Systems offline. Tap the mic button to begin.\n\n",
            markup=True, size_hint_y=None, halign='left', valign='top',
            color=(0.85, 0.92, 1, 1), font_size='15sp')
        self.chat_history.bind(
            width=lambda label, width: setattr(label, 'text_size', (width, None)),
            texture_size=lambda label, size: setattr(label, 'height', size[1]))
        self.scroll = ScrollView()
        self.scroll.add_widget(self.chat_history)
        self.history_popup = Popup(title='Chat History', content=self.scroll,
                                   size_hint=(0.9, 0.7))

        bottom_bar = BoxLayout(orientation='horizontal', size_hint=(1, None),
                               height=dp(56), spacing=12)
        self.history_btn = IconButton(icon="list", size_hint=(0.3, 1),
                                  background_normal='',
                                  background_color=(0.08, 0.2, 0.35, 1),
                                  font_size='15sp')
        self.history_btn.bind(on_release=lambda x: self.history_popup.open())
        bottom_bar.add_widget(self.history_btn)

        self.toggle_btn = IconButton(icon="mic", size_hint=(0.7, 1),
                                 background_normal='',
                                 background_color=(0.05, 0.45, 0.35, 1),
                                 font_size='17sp', bold=True)
        self.toggle_btn.bind(on_press=self.toggle_jarvis)
        bottom_bar.add_widget(self.toggle_btn)
        layout.add_widget(bottom_bar)

        if platform == 'android':
            request_permissions([Permission.RECORD_AUDIO, Permission.CAMERA,
                                 Permission.CALL_PHONE, Permission.READ_CONTACTS,
                                 "android.permission.POST_NOTIFICATIONS"])
            self.init_android_systems()

        if not self.api_key:
            Clock.schedule_once(lambda dt: self.ask_key_popup(), 1)
        self.load_history()
        return layout

    def start_background_service(self):
        try:
            service = autoclass('org.jarvis.jarvisai.ServiceJarvis')
            service.start(PythonActivity.mActivity, '')
        except Exception as e:
            print("Service start error:", e)

    def on_pause(self):
        return True

    def key_path(self):
        return os.path.join(self.user_data_dir, "api_key.txt")

    def load_saved_key(self):
        try:
            with open(self.key_path()) as f:
                return f.read().strip()
        except Exception:
            return ""

    def ask_key_popup(self):
        content = BoxLayout(orientation='vertical', padding=10, spacing=10)
        content.add_widget(Label(text="Paste your Gemini API key below:"))
        text_input = TextInput(hint_text="API key", multiline=False)
        content.add_widget(text_input)
        save_btn = Button(text="Save Key", size_hint_y=None, height=50)
        content.add_widget(save_btn)
        popup = Popup(title="API Key", content=content,
                      size_hint=(0.9, 0.45), auto_dismiss=True)

        def on_save(instance):
            value = text_input.text.strip()
            if not value:
                return
            try:
                with open(self.key_path(), "w") as f:
                    f.write(value)
            except Exception as e:
                print("Key save error:", e)
            self.api_key = value
            popup.dismiss()

        save_btn.bind(on_press=on_save)
        popup.open()

    def load_history(self):
        filepath = os.path.join(self.user_data_dir, "history.json")
        if os.path.exists(filepath):
            try:
                with open(filepath, "r", encoding="utf-8") as f:
                    data = json.load(f)
                if data:
                    self.chat_history.text = "\n".join(data) + "\n"
            except Exception:
                pass

    def save_history(self):
        filepath = os.path.join(self.user_data_dir, "history.json")
        try:
            with open(filepath, "w", encoding="utf-8") as f:
                json.dump(self.chat_history.text.splitlines(), f)
        except Exception:
            pass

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
        self.speech_intent.putExtra(RecognizerIntent.EXTRA_LANGUAGE, "en-IN")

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
            self.is_awake = False
            self.start_background_service()
            self.toggle_btn.set_icon("stop")
            self.toggle_btn.background_color = (0.55, 0.1, 0.12, 1)
            self.respond("Jarvis online. Say Jarvis when you need me.")
        else:
            self.is_active = False
            self.is_awake = False
            self.toggle_btn.set_icon("mic")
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

        for tail in (" ka matlab batao", " ka matlab kya hai", " ka matlab"):
            if lower.endswith(tail):
                word = lower[:-len(tail)].replace("jarvis", "").strip()
                meaning = HINDI_TO_ENGLISH.get(word) or ENGLISH_TO_HINDI.get(word)
                if meaning:
                    self.respond(f"{word} means {meaning}.")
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
            key = (self.api_key or "").strip()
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
        self.save_history()


if __name__ == "__main__":
    JarvisApp().run()
