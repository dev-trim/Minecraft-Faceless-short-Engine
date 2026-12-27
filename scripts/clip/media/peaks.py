import wave

import numpy as np

def find_peaks(audio: str, rise_db: float = 9, min_gap: float = 0.3) -> list[float]:
    "Find the peaks in the audio of the clip"
    with wave.open(audio) as w:
        rate, channels = w.getframerate(), w.getnchannels()
        data = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16)

    mono = data.reshape(-1, channels).astype(np.float32).mean(axis=1)
    hop = rate // 50  
    chunks = mono[: len(mono) // hop * hop].reshape(-1, hop)
    db = 20 * np.log10(np.sqrt((chunks ** 2).mean(axis=1)) + 1)

    peaks = []
    for i in range(5, len(db)):
        t = i * hop / rate
        sudden = db[i] - np.median(db[i - 5:i]) >= rise_db
        if sudden and (not peaks or t - peaks[-1] >= min_gap):
            peaks.append(round(t, 2))
    return peaks