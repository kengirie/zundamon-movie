"""台本の1章ぶんを VOICEVOX で文ごとに音声化し、長さからタイムラインを作る。

使い方: python3 tools/synth.py 3
（別の台本: SCRIPT=lemon.md LEAD_IN=2 python3 tools/synth.py lemon）
出力:   audio/ch3/<文ID>.wav, audio/ch3/narration.wav, src/data/ch3.json
"""
import json, os, re, sys, wave, urllib.parse, urllib.request
import numpy as np

HOST = os.environ.get("VOICEVOX_HOST", "http://127.0.0.1:50021")
SPEAKER = int(os.environ.get("VOICEVOX_SPEAKER", "84"))   # 青山龍星（しっとり）
SPEED = float(os.environ.get("VOICEVOX_SPEED", "0.95"))
SR = 24000
FPS = 30
LEAD_IN = float(os.environ.get("LEAD_IN", "3.6"))      # 章タイトルカードの長さ（ナレーションなし）
GAP = 0.55         # 文と文のあいだの間（ま）
TAIL = 1.8         # 章の終わりの余韻

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ch = sys.argv[1]
out_dir = os.path.join(root, "audio", f"ch{ch}")
os.makedirs(out_dir, exist_ok=True)

readings = json.load(open(os.path.join(root, "script", "readings.json"), encoding="utf-8"))
keys = sorted(readings, key=len, reverse=True)  # 長い語から置換する


def to_reading(text):
    for k in keys:
        text = text.replace(k, readings[k])
    return text


def post(path, params, body=None):
    url = f"{HOST}{path}?{urllib.parse.urlencode(params)}"
    data = json.dumps(body).encode() if body is not None else b""
    req = urllib.request.Request(url, data=data, method="POST", headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=180) as r:
        return r.read()


def synth(text):
    q = json.loads(post("/audio_query", {"text": to_reading(text), "speaker": SPEAKER}))
    q["speedScale"] = SPEED
    q["prePhonemeLength"] = 0.05
    q["postPhonemeLength"] = 0.2
    q["outputSamplingRate"] = SR
    q["outputStereo"] = False
    return post("/synthesis", {"speaker": SPEAKER}, q)


script = open(os.path.join(root, "script", os.environ.get("SCRIPT", "script.md")), encoding="utf-8").read()
sents = re.findall(rf"^- \*\*({ch}-\d+)\*\* (.+)$", script, re.M)
assert sents, f"章{ch}の文が見つからない"

pcm_all, timeline, t = [], [], LEAD_IN
pcm_all.append(np.zeros(int(LEAD_IN * SR), dtype=np.int16))
for sid, text in sents:
    wav_path = os.path.join(out_dir, f"{sid}.wav")
    if not os.path.exists(wav_path):
        open(wav_path, "wb").write(synth(text))
    with wave.open(wav_path) as w:
        n = w.getnframes()
        pcm = np.frombuffer(w.readframes(n), dtype=np.int16)
    dur = n / SR
    timeline.append({"id": sid, "text": text, "start": round(t, 3), "end": round(t + dur, 3)})
    pcm_all.append(pcm)
    pcm_all.append(np.zeros(int(GAP * SR), dtype=np.int16))
    t += dur + GAP
total = t - GAP + TAIL
pcm_all[-1] = np.zeros(int(TAIL * SR), dtype=np.int16)

narr = np.concatenate(pcm_all)
with wave.open(os.path.join(out_dir, "narration.wav"), "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(narr.tobytes())

json.dump({"chapter": int(ch) if ch.isdigit() else ch, "fps": FPS, "leadIn": LEAD_IN, "total": round(total, 3),
           "durationInFrames": int(round(total * FPS)), "sentences": timeline},
          open(os.path.join(root, "src", "data", f"ch{ch}.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(f"章{ch}: {len(timeline)}文, 全体 {total:.1f}秒 ({total/60:.1f}分), 音声の実測 {len(narr)/SR:.1f}秒")
