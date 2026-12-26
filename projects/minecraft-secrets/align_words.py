
import json
import re
import difflib
from pathlib import Path
from unidecode import unidecode
from faster_whisper import WhisperModel

BASE = Path(__file__).parent
AUDIO = BASE / "audio" / "vo.wav"
SCRIPT = BASE / "SCRIPT.txt"
OUTPUT = BASE / "audio" / "words.json"


def normalize(word):
    word = unidecode(word.lower())
    return re.sub(r"[^a-z0-9]", "", word)


# Read narration
text = SCRIPT.read_text(encoding="utf-8")

# Ignore headings and Markdown formatting
text = re.sub(r"\*\*.*?\*\*", " ", text)
script_words = text.split()

words = [{"w": word} for word in script_words]

print("Loading Faster-Whisper model...")

model = WhisperModel(
    "small",
    device="cpu",
    compute_type="int8"
)

print("Transcribing audio...")

segments, info = model.transcribe(
    str(AUDIO),
    word_timestamps=True,
    vad_filter=True
)

recognized = []

for segment in segments:
    for word in segment.words:
        recognized.append({
            "w": word.word.strip(),
            "s": round(word.start, 3),
            "e": round(word.end, 3)
        })

# Save raw recognition
raw_path = OUTPUT.with_name("words_raw.json")
raw_path.write_text(
    json.dumps(recognized, ensure_ascii=False, indent=2),
    encoding="utf-8"
)

# Normalize both script and Whisper words
script_normalized = [normalize(w["w"]) for w in words]
recognized_normalized = [normalize(w["w"]) for w in recognized]

# Align script words with recognized words
matcher = difflib.SequenceMatcher(
    a=script_normalized,
    b=recognized_normalized,
    autojunk=False
)

for i, j, count in matcher.get_matching_blocks():
    for k in range(count):
        words[i + k]["s"] = recognized[j + k]["s"]
        words[i + k]["e"] = recognized[j + k]["e"]

matched = sum("s" in word for word in words)

# Interpolate unmatched words
i = 0

while i < len(words):
    if "s" in words[i]:
        i += 1
        continue

    j = i

    while j < len(words) and "s" not in words[j]:
        j += 1

    start = words[i - 1]["e"] if i else 0
    end = words[j]["s"] if j < len(words) else recognized[-1]["e"]

    step = (end - start) / (j - i)

    for k in range(i, j):
        words[k]["s"] = round(start + (k - i) * step, 3)
        words[k]["e"] = round(start + (k - i + 1) * step, 3)
        words[k]["guess"] = True

OUTPUT.write_text(
    json.dumps(words, ensure_ascii=False, indent=2),
    encoding="utf-8"
)

print("\nAlignment complete!")
print(f"Language detected: {info.language}")
print(f"Script words: {len(words)}")
print(f"Recognized words: {len(recognized)}")
print(f"Direct matches: {matched}")
print(f"Interpolated: {len(words) - matched}")
print(f"Output: {OUTPUT}")
