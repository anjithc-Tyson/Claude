#!/usr/bin/env python3
"""Feature-tracking video stabilizer for low-texture interiors (white panel walls).

usage: stab.py IN.mp4 OUT.mp4 [--zoom 1.12] [--sigma 18]
Tracks corners (panel seams, evaporators, lights) with pyramidal Lucas-Kanade, estimates a similarity transform
per frame (RANSAC), smooths the camera path with a Gaussian, and warps each frame onto the smooth path with a fixed
crop zoom so no borders show.
"""
import subprocess, sys
import cv2, numpy as np

src, dst = sys.argv[1], sys.argv[2]
zoom = float(sys.argv[sys.argv.index('--zoom') + 1]) if '--zoom' in sys.argv else 1.12
sigma = float(sys.argv[sys.argv.index('--sigma') + 1]) if '--sigma' in sys.argv else 18.0
mode = sys.argv[sys.argv.index('--mode') + 1] if '--mode' in sys.argv else 'feat'
norot = '--norot' in sys.argv

cap = cv2.VideoCapture(src)
fps = cap.get(cv2.CAP_PROP_FPS) or 30
frames = []
while True:
    ok, f = cap.read()
    if not ok: break
    frames.append(f)
n = len(frames); h, w = frames[0].shape[:2]

# per-frame motion (dx, dy, da) between consecutive frames
clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8, 8))
def gray(f): return clahe.apply(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY))
motion = np.zeros((n, 3))
prev = gray(frames[0])
for i in range(1, n):
    cur = gray(frames[i])
    pts = cv2.goodFeaturesToTrack(prev, maxCorners=400, qualityLevel=0.005, minDistance=12, blockSize=7)
    m = None
    if mode == 'feat' and pts is not None and len(pts) >= 8:
        nxt, st, _ = cv2.calcOpticalFlowPyrLK(prev, cur, pts, None, winSize=(31, 31), maxLevel=4)
        good = st.reshape(-1) == 1
        if good.sum() >= 8:
            m, inl = cv2.estimateAffinePartial2D(pts[good], nxt[good], method=cv2.RANSAC, ransacReprojThreshold=2.0)
    if m is None:   # fall back to phase correlation (translation only)
        (dx, dy), _ = cv2.phaseCorrelate(prev.astype(np.float32), cur.astype(np.float32)); da = 0.0
    else:
        dx, dy, da = m[0, 2], m[1, 2], np.arctan2(m[1, 0], m[0, 0])
    motion[i] = (dx, dy, 0.0 if norot else da)
    prev = cur

traj = np.cumsum(motion, axis=0)
# Gaussian-smoothed path (edge-padded)
r = int(3 * sigma)
k = np.exp(-0.5 * (np.arange(-r, r + 1) / sigma) ** 2); k /= k.sum()
pad = np.pad(traj, ((r, r), (0, 0)), mode='edge')
smooth = np.stack([np.convolve(pad[:, j], k, mode='valid') for j in range(3)], axis=1)
corr = smooth - traj
# never correct more than the crop margin allows
mx, my = (zoom - 1) * w / 2 * 0.95, (zoom - 1) * h / 2 * 0.95
corr[:, 0] = np.clip(corr[:, 0], -mx, mx); corr[:, 1] = np.clip(corr[:, 1], -my, my); corr[:, 2] = np.clip(corr[:, 2], -0.05, 0.05)

ff = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{w}x{h}', '-r', str(fps),
                       '-i', '-', '-c:v', 'libx264', '-crf', '8', '-preset', 'fast', '-pix_fmt', 'yuv420p', dst], stdin=subprocess.PIPE)
cx, cy = w / 2, h / 2
for i, f in enumerate(frames):
    dx, dy, da = corr[i]
    c, s = np.cos(da) * zoom, np.sin(da) * zoom
    # rotate/scale about the centre, then shift by the correction
    M = np.array([[c, -s, (1 - c) * cx + s * cy + dx * zoom], [s, c, (1 - c) * cy - s * cx + dy * zoom]])
    ff.stdin.write(cv2.warpAffine(f, M, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT).tobytes())
ff.stdin.close(); ff.wait()
print(f'{n} frames, max correction {np.abs(corr[:, :2]).max():.1f}px / {np.degrees(np.abs(corr[:, 2]).max()):.2f}deg')
