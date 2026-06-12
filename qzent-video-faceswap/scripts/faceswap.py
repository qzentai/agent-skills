import argparse, sys
import qzent_client as q

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--video", required=True); p.add_argument("--face", required=True)
    p.add_argument("--model", default="wan-pro")
    a = p.parse_args()
    try:
        sub = q.post("/video/face-swap", {"videoUrl": a.video, "imageUrl": a.face, "model": a.model})["data"]
        print(f"已提交 task_id={sub['task_id']}，扣 {sub.get('charged_points')} 积分")
        res = q.poll_task(sub["task_id"])
        print("✅ 视频:", res.get("video_url"))
    except q.QzentError as e:
        print("❌", e); sys.exit(1)

if __name__ == "__main__": main()
