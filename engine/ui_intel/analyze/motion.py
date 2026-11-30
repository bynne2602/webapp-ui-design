"""uid analyze motion <video>: P4 — mới đọc được metadata (ffprobe). Ước lượng keyframe/easing CHƯA làm."""
from __future__ import annotations

import json
import shutil
import subprocess


def analyze(path: str) -> dict:
    if not shutil.which("ffprobe"):
        return {"error": "cần ffprobe (ffmpeg) trong PATH", "implemented": False}
    out = subprocess.run(["ffprobe", "-v", "quiet", "-print_format", "json", "-show_format", "-show_streams", path],
                         capture_output=True, text=True, check=False)
    meta = json.loads(out.stdout or "{}")
    v = next((s for s in meta.get("streams", []) if s.get("codec_type") == "video"), {})
    return {"duration_ms": int(float(meta.get("format", {}).get("duration", 0)) * 1000), "w": v.get("width"), "h": v.get("height"),
            "fps": v.get("r_frame_rate"), "implemented": False,
            "notes": ["chưa ước lượng keyframe/duration từng chuyển động/easing — kế hoạch P4 (frame diff + fit cubic-bezier)"]}
