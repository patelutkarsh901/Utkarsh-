from jnius import autoclass, PythonJavaClass, java_method
from time import sleep

# Kivy Android Service Setup
Service = autoclass('org.kivy.android.PythonService')
service = Service.mService

context = service.getApplicationContext()
PowerManager = context.getSystemService("power")

wake_lock = PowerManager.newWakeLock(1, "Service:WakeLock")
wake_lock.acquire()

# Android SpeechRecognizer Setup
SpeechRecognizer = autoclass('android.speech.SpeechRecognizer')
Intent = autoclass('android.content.Intent')
RecognizerIntent = autoclass('android.speech.RecognizerIntent')
PythonActivity = autoclass('org.kivy.android.PythonActivity')

class SpeechListener(PythonJavaClass):
    __javainterfaces__ = ['android/speech/RecognitionListener']
    __javacontext__ = 'app'

    @java_method('(Landroid/os/Bundle;)V')
    def onReadyForSpeech(self, params):
        pass

    @java_method('()V')
    def onBeginningOfSpeech(self):
        pass

    @java_method('(F)V')
    def onRmsChanged(self, rmsdB):
        pass

    @java_method('([B)V')
    def onBufferReceived(self, buffer):
        pass

    @java_method('()V')
    def onEndOfSpeech(self):
        pass

    @java_method('(I)V')
    def onError(self, error):
        # Error होने पर फिर से लिसनर शुरू करें
        self.start_listening()

    @java_method('(Landroid/os/Bundle;)V')
    def onResults(self, results):
        matches = results.getStringArrayList(SpeechRecognizer.RESULTS_RECOGNITION)
        if matches and matches.size() > 0:
            text = matches.get(0).lower()
            if "jarvis" in text:
                # यहाँ वेक-वर्ड मिलने पर अपेक्षित कार्रवाई करें
                pass
        self.start_listening()

    @java_method('(ILandroid/os/Bundle;)V')
    def onPartialResults(self, partialResults):
        pass

    @java_method('(ILandroid/os/Bundle;)V')
    def onEvent(self, eventType, params):
        pass

    def start_listening(self):
        intent = Intent(RecognizerIntent.ACTION_RECOGNIZE_SPEECH)
        intent.putExtra(RecognizerIntent.EXTRA_LANGUAGE_MODEL, RecognizerIntent.LANGUAGE_MODEL_FREE_FORM)
        intent.putExtra(RecognizerIntent.EXTRA_PARTIAL_RESULTS, True)
        
        # UI थ्रेड पर लिसनिंग शुरू करने के लिए
        PythonActivity.mActivity.runOnUiThread(lambda: self.recognizer.startListening(intent))

def init_speech():
    listener = SpeechListener()
    recognizer = SpeechRecognizer.createSpeechRecognizer(context)
    recognizer.setRecognitionListener(listener)
    listener.recognizer = recognizer
    listener.start_listening()

# लिसनर शुरू करें
init_speech()

try:
    while True:
        sleep(5)
except KeyboardInterrupt:
    pass
finally:
    wake_lock.release()
