from TTS.api import TTS
import sounddevice as sd

tts = TTS("tts_models/es/css10/vits")

def speak(text):
    print("Pasa al modelo")
    wav = tts.tts(text, speaker_wav="libro2.mp3")
    print("ya lo proceso")
    sd.play(wav, 22050)
    print("lo reproduce")
    sd.wait()
