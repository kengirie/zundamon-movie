"""コードで合成した、ごく静かな環境音（低い持続音）を作る。著作権の問題がない自作の音。
使い方: python3 tools/ambient.py <秒数> <出力wav>
"""
import sys, wave
import numpy as np
dur, out = float(sys.argv[1]), sys.argv[2]
SR = 48000
t = np.arange(int(dur * SR)) / SR
sig = np.zeros_like(t)
for f, a, d in [(55.0, 1.0, 0.0), (82.41, 0.6, 0.12), (110.0, 0.45, -0.1), (164.81, 0.25, 0.2), (220.0, 0.12, -0.15)]:
    lfo = 0.75 + 0.25 * np.sin(2 * np.pi * (0.05 + 0.013 * f / 55) * t + f)
    sig += a * lfo * (np.sin(2 * np.pi * (f + d) * t) + 0.5 * np.sin(2 * np.pi * (f - d) * t))
sig /= np.max(np.abs(sig))
fade = np.minimum(1, np.minimum(t / 3.0, (dur - t) / 3.0))
sig = (sig * fade * 0.5 * 32767).astype(np.int16)
with wave.open(out, "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(sig.tobytes())
