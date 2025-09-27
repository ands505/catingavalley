import speech_recognition as sr

r = sr.Recognizer()
mic = sr.Microphone()

with mic as source:
    r.adjust_for_ambient_noise(source)
    print("🎤 Fale algo... (Ctrl+C para sair)")
    try:
        while True:
            audio = r.listen(source, phrase_time_limit=3)  # captura blocos de ~4s
            try:
                texto = r.recognize_google(audio, language="pt-BR")
                print(f"{texto}")

            except sr.UnknownValueError:
                print("...")
    except KeyboardInterrupt:
        print("\nEncerrado.")
