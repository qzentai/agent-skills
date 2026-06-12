---
name: qzent-video-faceswap
description: 用 qzent 平台做视频换人/换脸（输入源视频 URL + 目标人脸图 URL）。当用户想"视频换脸/换人/把视频里的人换成某张脸"且愿用 qzent 积分时使用。需环境变量 QZENT_API_KEY。
license: Proprietary
---

# qzent 视频换人
## 用法
`python scripts/faceswap.py --video <源视频url> --face <人脸图url> --model wan-pro`
（wan-std 标准/便宜，wan-pro 专业/更佳）。脚本内部提交+轮询，直接给换好的视频 URL。
## 前置/报错
同 qzent-video-generate（需 QZENT_API_KEY；积分不足提示充值）。
