# ResearchSummary-RL-boxing

人形机器人拳击演示视频的集中对比：开源论文项目的仿真与真机片段、厂商发布、赛事回放，按“自主 / 混合 / 遥操作”和“仿真 / 真机”标注。

在线站点：**https://pico4robot.github.io/ResearchSummary-RL-boxing/**

## 内容

| 组 | 内容 |
|---|---|
| A 开源/仿真 | HoloBoxing、RoboStriker、X-Box、SMPLOlympics、SLMP、g1-motion-lab |
| B 开源/真机 | RoboStriker 零样本真机、X-Box 真机三组、HoloMotion-2 五点接口 |
| C 商业/赛事 | 宇树官方片、CMG 2025、URKL 揭幕/上海、REK、T800 对人类 |
| D 交互 | GGSD 在线 demo（外部） |

判断口径：

- **自主**：策略输出关节或目标。
- **混合**：人给高层意图，机载负责平衡与执行。
- **遥操作**：人直接控动作。

## 使用

页面可按标签筛选。视频已降到在线可播码率：

- 短片段最长边 720p、CRF 30。
- 长赛事裁到 10 分钟、480p。
- 动图转 mp4。

素材不是同一套评测，时长、剪辑、对手、场地都不同，不能直接当强弱排名。

## 本地运行

```bash
./serve.sh          # http://127.0.0.1:8765/
./serve.sh 9000
```

`server.py` 支持 Range 请求，视频可拖动。仅监听 `127.0.0.1`。

## 结构

```
index.html   页面
index.md     文字索引
assets/      压缩后的视频与图片
serve.sh     本地服务入口
server.py    静态服务（Range）
.nojekyll    关闭 Jekyll 处理
```

## 来源与版权

- 开源项目：HoloMotion、RoboStriker、X-Box、SLMP、SMPLOlympics、g1-motion-lab 的项目页与论文。
- 商业与赛事：宇树官网/B 站、央视频、URKL、REK。
- 视频版权归各主体，本站为研究用途的压缩副本；原始链接保留在每张卡片底部。
- HoloBoxing 集锦对应 21.4 分钟长版本，不是论文的 7 分钟版本。

## 说明

整理于 2026-12-11。引用数据以各论文和官方规则为准。
