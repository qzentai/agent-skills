import argparse, sys
import qzent_client as q

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--models", action="store_true")
    p.add_argument("--model"); p.add_argument("--prompt", default="")
    p.add_argument("--duration", type=int, default=5); p.add_argument("--mode", default="std")
    p.add_argument("--aspect", default="9:16"); p.add_argument("--audio", action="store_true")
    p.add_argument("--first-frame"); p.add_argument("--last-frame")
    p.add_argument("--ref", action="append", default=[])
    a = p.parse_args()
    try:
        if a.models:
            print(q.get("/video/models")["data"]); return
        if not a.model: print("需要 --model（先 --models 查）"); sys.exit(2)
        body = {"model": a.model, "prompt": a.prompt, "duration": a.duration,
                "mode": a.mode, "aspectRatio": a.aspect, "generateAudio": a.audio,
                "firstFrameUrl": a.first_frame, "lastFrameUrl": a.last_frame,
                "referenceImageUrls": a.ref}
        sub = q.post("/video/generate", body)["data"]
        print(f"已提交 task_id={sub['task_id']}，扣 {sub.get('charged_points')} 积分")
        res = q.poll_task(sub["task_id"])
        print("✅ 视频:", res.get("video_url"))
    except q.QzentError as e:
        print("❌", e); sys.exit(1)

if __name__ == "__main__": main()
