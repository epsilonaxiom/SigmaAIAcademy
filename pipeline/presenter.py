"""presenter.py <portrait> <audio.wav> <out.mp4> [fps]  -> square talking-head video (Wav2Lip on a still portrait, CPU)."""
import sys, math, subprocess, numpy as np, cv2, torch
sys.path.insert(0, "/tmp/w2l")
import audio as A
from models.wav2lip import Wav2Lip
img_p, wav_p, out_p = sys.argv[1:4]; fps = int(sys.argv[4]) if len(sys.argv) > 4 else 30
SIZE = 384
img = cv2.resize(cv2.imread(img_p), (SIZE, SIZE), interpolation=cv2.INTER_LANCZOS4)
# face box as fractions of the portrait (left, top, right, bottom): eyebrows to chin, cheek to cheek
bx = [float(v) for v in (sys.argv[5] if len(sys.argv) > 5 else '0.32,0.25,0.68,0.68').split(',')]
x1, y1, x2, y2 = [int(v * SIZE) for v in bx]
print("face box", x1, y1, x2, y2)
ck = torch.load("/tmp/w2l/wav2lip_gan.pth", map_location="cpu", weights_only=True)
if isinstance(ck, dict):
    m = Wav2Lip(); m.load_state_dict({k.replace("module.", ""): v for k, v in ck["state_dict"].items()})
else: m = ck
m.eval(); torch.set_num_threads(4)
wav = A.load_wav(wav_p, 16000); mel = A.melspectrogram(wav)
n = int(len(wav) / 16000 * fps); chunks = []
for i in range(n):
    s = int(i * 80.0 / fps)
    c = mel[:, s:s + 16] if s + 16 <= mel.shape[1] else mel[:, -16:]
    chunks.append(c)
# frame energy for silence gating (keep mouth at rest when nobody speaks)
hop = 16000 / fps; en = np.array([np.sqrt(np.mean(wav[int(i * hop):int((i + 1) * hop)] ** 2) + 1e-9) for i in range(n)])
en = np.convolve(en, np.ones(5) / 5, mode="same"); talk = np.clip(en / 0.02, 0, 1)
face = cv2.resize(img[y1:y2, x1:x2], (96, 96)); masked = face.copy(); masked[48:] = 0
inp = np.concatenate([masked, face], axis=2).astype(np.float32) / 255.0
inp = torch.from_numpy(inp.transpose(2, 0, 1))[None]
fw, fh = x2 - x1, y2 - y1
mask = np.zeros((fh, fw), np.float32); cv2.ellipse(mask, (fw // 2, int(fh * 0.74)), (int(fw * 0.30), int(fh * 0.20)), 0, 0, 360, 1.0, -1)
mask = cv2.GaussianBlur(mask, (0, 0), fw * 0.05)[..., None]
ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{SIZE}x{SIZE}", "-r", str(fps), "-i", "-",
                       "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", out_p], stdin=subprocess.PIPE)
B = 32; rest = img[y1:y2, x1:x2].astype(np.float32)
for b in range(0, n, B):
    mb = torch.from_numpy(np.stack(chunks[b:b + B]).astype(np.float32))[:, None]
    with torch.no_grad(): out = m(mb, inp.repeat(len(mb), 1, 1, 1))
    out = (out.numpy().transpose(0, 2, 3, 1) * 255.0)
    for j, o in enumerate(out):
        i = b + j; fr = img.copy()
        g = cv2.resize(o, (fw, fh), interpolation=cv2.INTER_CUBIC)
        a = mask * talk[i]
        fr[y1:y2, x1:x2] = np.clip(g * a + rest * (1 - a), 0, 255).astype(np.uint8)
        t = i / fps  # gentle head sway so the still does not look frozen
        M = cv2.getRotationMatrix2D((SIZE / 2, SIZE * 0.62), 0.9 * math.sin(t * 0.9) + 0.4 * math.sin(t * 2.3), 1.035 + 0.006 * math.sin(t * 1.4))
        M[0, 2] += 1.6 * math.sin(t * 0.7); M[1, 2] += 1.2 * math.sin(t * 1.9) * (0.4 + 0.6 * talk[i])
        ff.stdin.write(cv2.warpAffine(fr, M, (SIZE, SIZE), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).tobytes())
    print(f"{min(n, b + B)}/{n}", flush=True)
ff.stdin.close(); ff.wait()
