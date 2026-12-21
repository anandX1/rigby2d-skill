"""Track one actor in a video with MediaPipe Pose (same model as Rigby2D's editor) and write the
track JSON that rigby2d core/mocap.js reads: {width, height, fps, frames: [{image, world} | null]}.
usage: python tools/anim/track.py video.mp4 out.json [fps]"""
import json, os, sys
os.environ.setdefault('GLOG_minloglevel', '2'); os.environ.setdefault('TF_CPP_MIN_LOG_LEVEL', '3')   # quiet MediaPipe's start-up log
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kitpaths import path as kit_path
import cv2
import mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions

if len(sys.argv) < 3: sys.exit(__doc__)
src, out = sys.argv[1], sys.argv[2]
model = kit_path('pose_model')
if not model or not os.path.exists(model): sys.exit(f'pose model not found ({model}); run setup.ps1 or fix pose_model in kit.json')
if not os.path.exists(src): sys.exit(f'no such video: {src}')
cap = cv2.VideoCapture(src)
vfps = cap.get(cv2.CAP_PROP_FPS)
fps = float(sys.argv[3]) if len(sys.argv) > 3 else vfps
W, H = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)), int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
opts = vision.PoseLandmarkerOptions(
    base_options=BaseOptions(model_asset_path=model),
    running_mode=vision.RunningMode.VIDEO, num_poses=1)
det = vision.PoseLandmarker.create_from_options(opts)
frames, i, step, t_next = [], 0, vfps / fps, 0.0
while True:
    ok, img = cap.read()
    if not ok: break
    if i + 1e-6 >= t_next:
        t_next += step
        rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        r = det.detect_for_video(mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb), int(i * 1000 / vfps))
        if r.pose_landmarks:
            lm, wl = r.pose_landmarks[0], r.pose_world_landmarks[0]
            frames.append({'image': [[round(p.x * W, 2), round(p.y * H, 2), round(p.z, 4), round(p.visibility or 0, 3)] for p in lm],
                           'world': [[round(p.x, 4), round(p.y, 4), round(p.z, 4)] for p in wl]})
        else:
            frames.append(None)
    i += 1
json.dump({'width': W, 'height': H, 'fps': fps, 'frames': frames}, open(out, 'w'))
print(f'{len(frames)} frames, {sum(f is not None for f in frames)} tracked, {W}x{H} @ {fps}')
