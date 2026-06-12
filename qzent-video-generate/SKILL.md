---
name: qzent-video-generate
description: 用 qzent 平台生成 AI 视频（文生/图生/首尾帧/参考图，多模型如可灵 Kling）。当用户想"生成视频/做条视频/图生视频"且愿用 qzent 积分时使用。需环境变量 QZENT_API_KEY（在 qzent 个人中心创建）。
license: Proprietary
---

# qzent 视频生成

## 何时用
用户要生成 AI 视频时。先用 `models` 看支持的模型与价格，再生成。

## 前置
环境变量 `QZENT_API_KEY`（qzent 个人中心 → API 密钥 创建）。可选 `QZENT_API_BASE`。

## 用法
1. 列模型/价格：`python scripts/generate.py --models`
2. 生成（内部已提交+轮询，直接给出视频 URL）：
   `python scripts/generate.py --model "Kling-3.0-Omni" --prompt "一只猫跳舞" --duration 5 --mode std --aspect 9:16 --audio`
   图生：加 `--first-frame <url>`；首尾帧：再加 `--last-frame <url>`；参考图：`--ref <url> --ref <url>`

## 报错
- 提示"积分不足"→ 让用户去 qzent 充值。
- 提示"未设置 QZENT_API_KEY"→ 指引创建并 export。
