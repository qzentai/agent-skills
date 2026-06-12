import os, json, time, urllib.request, urllib.error

BASE = os.environ.get("QZENT_API_BASE", "https://www.qzent.ai/zent-api/open/v1")
KEY  = os.environ.get("QZENT_API_KEY")

class QzentError(Exception): pass

def _req(method, path, body=None):
    if not KEY:
        raise QzentError("未设置环境变量 QZENT_API_KEY（在 qzent 个人中心创建）")
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(BASE + path, data=data, method=method,
        headers={"Authorization": "Bearer " + KEY, "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        try: j = json.loads(e.read().decode())
        except Exception: j = {"message": str(e)}
        raise QzentError(f"[{j.get('code', e.code)}] {j.get('message','请求失败')}")

def get(path): return _req("GET", path)
def post(path, body): return _req("POST", path, body)

def poll_task(task_id, interval=5, timeout=600):
    """轮询直到 completed/failed 或超时，返回 data"""
    waited = 0
    while waited < timeout:
        d = get(f"/task/{task_id}").get("data", {})
        st = d.get("status")
        if st == "completed":
            return d
        if st == "failed":
            raise QzentError("生成失败: " + (d.get("fail_reason") or "未知原因"))
        print(f"… 生成中（{waited}s）", flush=True)
        time.sleep(interval); waited += interval
    raise QzentError(f"超时（{timeout}s）未完成，可稍后用 task_id={task_id} 再查")
