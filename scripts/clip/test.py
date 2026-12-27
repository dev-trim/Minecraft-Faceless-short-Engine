from faster_whisper import WhisperModel
print("loading...", flush=True)
model = WhisperModel(r"C:\Users\achar\.cache\huggingface\hub\models--openai--whisper-large-v3", device="cuda", compute_type="float16")
print("loaded, transcribing...", flush=True)