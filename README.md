# qzent Agent Skills

调用 [qzent](https://www.qzent.ai) 开放 API 的 Agent Skills 集合，让各类 AI Agent（Claude Code、OpenClaw 等）直接生成视频、做视频换脸。脚本仅用 Python 3 标准库，无需安装依赖。

包含两个技能：

| Skill | 用途 |
|-------|------|
| `qzent-video-generate` | AI 视频生成（文生/图生/首尾帧/参考图，多模型如可灵 Kling） |
| `qzent-video-faceswap` | 视频换人/换脸（源视频 + 目标人脸图） |

## 安装

每个 Agent 装 skill 的方式不同，任选其一：

- **手动放入 skills 目录**：把 `qzent-video-generate/`、`qzent-video-faceswap/` 整个目录拷进你的 Agent 的 skills 目录（如 `~/.claude/skills/`）。
- **`npx skills add`**：

  ```bash
  npx skills add qzent-video-generate
  npx skills add qzent-video-faceswap
  ```

- **OpenClaw 注册表**：在 OpenClaw 注册表中搜索 `qzent-video-generate` / `qzent-video-faceswap` 并启用。

> 每个 skill 目录自带一份 `scripts/qzent_client.py`，自包含、可独立拷贝。

## 配置

在 qzent 个人中心 → API 密钥 创建一个 key，然后设置环境变量：

```bash
export QZENT_API_KEY=qz_live_xxxxxxxxxxxxxxxx
# 可选：自建/测试环境覆盖默认 BASE
export QZENT_API_BASE=https://www.qzent.ai/zent-api/open/v1
```

调用会消耗 qzent 积分，积分不足时脚本会提示充值。

## 用法示例

### 视频生成

```bash
# 1. 先看支持的模型与价格
python qzent-video-generate/scripts/generate.py --models

# 2. 文生视频
python qzent-video-generate/scripts/generate.py \
  --model "Kling-3.0-Omni" --prompt "一只猫在跳舞" \
  --duration 5 --mode std --aspect 9:16 --audio

# 图生视频：加首帧
python qzent-video-generate/scripts/generate.py \
  --model "Kling-3.0-Omni" --prompt "镜头缓缓推进" --first-frame https://.../first.jpg

# 首尾帧：再加尾帧
python qzent-video-generate/scripts/generate.py \
  --model "Kling-3.0-Omni" --prompt "..." \
  --first-frame https://.../first.jpg --last-frame https://.../last.jpg

# 参考图（可多张）
python qzent-video-generate/scripts/generate.py \
  --model "Kling-3.0-Omni" --prompt "..." \
  --ref https://.../a.jpg --ref https://.../b.jpg
```

脚本内部已自动提交任务并轮询，直接输出最终视频 URL。

### 视频换脸

```bash
python qzent-video-faceswap/scripts/faceswap.py \
  --video https://.../source.mp4 \
  --face  https://.../face.jpg \
  --model wan-pro     # wan-std 标准/便宜，wan-pro 专业/更佳
```

同样自动提交 + 轮询，直接给出换好脸的视频 URL。

## License

Proprietary.
