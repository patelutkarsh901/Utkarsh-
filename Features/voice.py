import os
from elevenlabs.client import ElevenLabs

# एनवायरनमेंट वेरिएबल से API की लें
api_key = os.environ.get("ELEVENLABS_API_KEY")
client = ElevenLabs(api_key=api_key)

def text_to_speech(text):
    # सिया का वॉइस आईडी यहाँ डालें
    voice_id = os.environ.get("VOICE_SIA")
    return client.text_to_speech.convert(
        text=text,
        voice_id=voice_id,
        model_id="eleven_multilingual_v2"
    )
  
