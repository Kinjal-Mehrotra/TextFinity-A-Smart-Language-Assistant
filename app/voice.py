from gtts import gTTS

def text_to_speech(text, filename='assets/audio.mp3'):
    tts = gTTS(text)
    tts.save(filename)
    return filename
