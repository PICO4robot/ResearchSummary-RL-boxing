# 人形机器人拳击演示视频对比

在线版：[https://pico4robot.github.io/ResearchSummary-RL-boxing/](https://pico4robot.github.io/ResearchSummary-RL-boxing/)；本地启动方式见 [README.md](README.md)。

使用前提：

- 视频来源为论文项目页、官方发布和赛事直播回放，**不是同一套评测**。时长、剪辑、对手、场地、护具都不同，只能比较行为特征，不能直接当强弱排名。
- “自主”指策略输出关节/目标；“遥操作/混合”指人类给动作或高层意图；“脚本”指回放固定动作序列。宣传片常把三者剪在一起，判断依据写在每一行。
- 素材已本地化；卡片底部的原始链接用于核对来源。

## 一句话结论

| 维度 | 开源侧 | 商业侧 |
|---|---|---|
| 主流形态 | 分层策略 + 自博弈/PSRO，仿真为主 | 动捕重定向 + 遥操作/混合控制，真机表演 |
| 真机自主对打 | RoboStriker、X-Box 有片段 | 宇树称 2026 年已实现端到端自动识别对打，但公开视频多为遥控 |
| 可复现性 | HoloBoxing、RoboStriker Preview、SMPLOlympics 可跑 | 硬件与软件包不公开 |

## A. 开源方法：仿真

| # | 方案 | 控制 | 内容 | 观察点 | 局限 | 视频 |
|---|---|---|---|---|---|---|
| A1 | HoloBoxing 长版本 | 自主（latent + 冻结控制器） | 21.4 分钟版本对 RoboStriker，6 人联赛集锦 | 距离控制、出拳后的重心回收、被压近身时的闪避 | 论文明确仅仿真，未上真机；集锦非整场 | [webp](assets/holoboxing_highlights.webp) |
| A2 | RoboStriker 自博弈 | 自主（latent LS-NFSP） | Isaac Lab 中两个 G1 对打 | 组合拳、贴身、攻防转换 | 训练后期画面，未标胜负与步数 | [mp4](assets/robostriker_selfplay.mp4) |
| A3 | RoboStriker 早期训练 | 自主 | Isaac Lab 训练过程 | 从乱打到成形的过程，可用于判断收敛速度 | 不是最终策略 | [mp4](assets/robostriker_train_early.mp4) |
| A4 | RoboStriker MuJoCo sim2sim | 自主 | MuJoCo 中的对打与单机动作 | 跨仿真器后的稳定性 | 只验证 sim2sim，不代表真机 | [1](assets/robostriker_mujoco1.mp4) / [2](assets/robostriker_mujoco2.mp4) |
| A5 | RoboStriker 长视频 | 自主 | 论文附带的完整对打 | 多回合行为分布 | 无解说与判分 | [mp4](assets/robostriker_long.mp4) |
| A6 | X-Box vs RoboStriker | 自主（离散指令 + PSRO） | 仿真对打 | 指令切换的频率、被反击后的恢复 | 作者选定片段 | [mp4](assets/xbox_sim_vs_robostriker.mp4) |
| A7 | X-Box vs baseline | 自主 | 仿真对打 | 与弱策略的压制方式 | baseline 非 SOTA | [mp4](assets/xbox_sim_vs_baseline.mp4) |
| A8 | SMPLOlympics boxing | 自主（PHC/AMP 体系） | 简化拳击任务 | 最小环境的基线行为 | 规则简化，非完整对抗策略 | [mp4](assets/smplolympics.mp4) |
| A9 | SLMP two-agent combat | 自主（球面 latent） | 两名物理角色对打 | 随机采样 latent 的动作多样性 | 只有 gif，无完整比赛 | [mp4](assets/slmp_combat.mp4) |
| A10 | g1-motion-lab 拳击组合 | 自主（BC + DAgger + PPO） | MuJoCo 单机打沙袋/步法 | 出拳衔接、步法、倒地恢复 | 单机、无对手、无真机 | [mp4](assets/g1lab_boxing.mp4) |
| A11 | g1-motion-lab 快速组合 | 自主 | 高频混合拳 | 动作频率上限与稳定性 | 同上 | [mp4](assets/g1lab_fastcombo.mp4) |
| A12 | g1-motion-lab 踢拳 | 自主 | 低踢 + 拳 | 下肢攻击后的平衡 | 同上 | [mp4](assets/g1lab_kicks.mp4) |

## B. 开源方法：真机

| # | 方案 | 控制 | 内容 | 观察点 | 局限 | 视频 |
|---|---|---|---|---|---|---|
| B1 | RoboStriker 真机 | 自主（零样本迁移） | G1 戴护具对打 | 接触后的重心、护具碰撞下的出拳 | 片段短、无连续回合 | [1](assets/robostriker_real1.mp4) / [2](assets/robostriker_real2.mp4) |
| B2 | X-Box A3 vs A3 | 自主 | 真机三回合 | 零摔倒、近身后的脱离 | 场地与护具受限 | [第 1 回合](assets/xbox_real_a3_a3_r1.mp4) / [2](assets/xbox_real_a3_a3_r2.mp4) / [3](assets/xbox_real_a3_a3_r3.mp4) |
| B3 | X-Box A3 vs G1 | 自主（跨本体同一套参数） | 真机三回合 | 不同身高臂展下的距离补偿 | 本体差异大，观感不对等 | [第 1 回合](assets/xbox_real_a3_g1_r1.mp4) / [2](assets/xbox_real_a3_g1_r2.mp4) / [3](assets/xbox_real_a3_g1_r3.mp4) |
| B4 | X-Box vs baseline 真机 | 自主 | A3 对 baseline A3/G1 | 与消融策略的差别 | baseline 非公开 SOTA | [A3 第 1 回合](assets/xbox_real_a3_baseA3_r1.mp4) / [2](assets/xbox_real_a3_baseA3_r2.mp4) / [3](assets/xbox_real_a3_baseA3_r3.mp4) / [对 baseline G1](assets/xbox_real_a3_baseG1_r1.mp4) |
| B5 | HoloMotion-2 五点接口真机拳击 | 自主（上游规划 + 冻结全身控制器） | G1 连续出拳、低身闪避、急停变向 | 只给骨盆/双腕/双踝目标时躯干与步法的补全质量 | 新闻页配图，非完整比赛 | [png](assets/holomotion2_boxing.png) |

## C. 商业与赛事

| # | 主体 | 控制 | 内容 | 观察点 | 局限 | 视频 |
|---|---|---|---|---|---|---|
| C1 | 宇树 G1 官方宣传片 | 遥操作 + 动捕脚本 | 打沙袋、对人、对 G1 | 起身速度、抗摔、动作幅度 | 剪辑密集，非自主决策 | [mp4](assets/unitree_official_trailer.mp4) |
| C2 | 宇树官网演示 | 遥控/体感/语音 | 直拳、勾拳、正蹬 | 三类操控方式的响应 | 营销素材 | [片段 2](assets/unitree_2.mp4) / [3](assets/unitree_3.mp4) |
| C3 | CMG 2025 机甲格斗擂台赛 | 人类操作员 | 4 台 G1、3 回合 × 2 分钟 | 判罚下的攻防取舍、倒地恢复 | 表演赛为主，操作水平差异大 | [mp4](assets/cmg_report.mp4) |
| C4 | URKL 揭幕夜 | 混合（操作员给意图，机载平衡） | T800 自由格斗、集锦 | 恢复测试、无头续战、5 回合判分 | 统一硬件，软件差异被规则部分掩盖 | [集锦](assets/urkl_highlights.mp4) / [比赛环节](assets/urkl_opening_match.mp4) |
| C5 | URKL 上海站 | 混合 | 全量剪辑、含 1v2 | 新增起身与跳跃膝 | 商业赛事剪辑 | [mp4](assets/urkl_shanghai.mp4) |
| C6 | REK 机器人格斗赛（CNET） | 遥操作 | 四台人形三场 | 纯遥控的上限与观感 | 无自主决策 | [mp4](assets/rek_cnet.mp4) |
| C7 | 众擎 T800 对人类 | 遥操作 | 八角笼对网红拳手 | 机器人对人类的力度与安全边界 | 表演性质 | [png](assets/t800_vs_human.png) |

## D. 可交互

| # | 内容 | 说明 |
|---|---|---|
| D1 | [GGSD 在线 demo](https://ggsd-demo.github.io/) | 需联网。浏览器内可接管 G1 的离散技能，直接感受“高层选技能、低层执行”的接口手感 |

## 横向对比

| 方案 | 自主程度 | 是否真机 | 对手 | 恢复能力展示 | 公开代码 |
|---|---|---|---|---|---|
| HoloBoxing | 全自主 | 否 | 策略 | 有起身，但靠控制器 | 是（Apache-2.0） |
| RoboStriker | 全自主 | 是 | 策略 | 有 | 预览（MIT） |
| X-Box | 全自主 | 是 | 策略/基线 | 零摔倒 | 否 |
| SLMP | 全自主 | 否 | 策略 | 有限 | 半成品 |
| g1-motion-lab | 全自主 | 否 | 沙袋 | 无 | 是（无许可） |
| SMPLOlympics | 全自主 | 否 | 策略 | 有限 | 是 |
| 宇树 G1-Boxing | 遥控/混合 | 是 | 人/机器人 | 强（4 秒起身） | 否 |
| URKL T800 | 混合 | 是 | 机器人 | 强（3 秒满分标准） | 否 |
| REK | 遥操作 | 是 | 机器人 | 中 | 否 |

## 观看建议

1. 先看 A6/A7 和 B2/B3：判断“自主对打”在仿真与真机上的差距，注意 X-Box 真机几乎不摔。
2. 再看 B1 与 B5：RoboStriker 的零样本真机片段、HoloMotion-2 的五点接口，是当前 sim2real 的两个极端做法。
3. 然后看 A1：HoloBoxing 集锦里多数得分靠判分而非有效接触，对照它的联赛数据（对 RoboStriker 有效接触 4:85）一起看。
4. 商业素材（C 组）只看工程完成度与安全设计，不要用来比较策略强弱。

## 引用与版权

- 开源项目视频按其仓库/项目页许可使用；Drive 文件版权归作者。
- 宇树、URKL、REK、CMG 视频版权归各自主体，转载需注明来源。
- HoloBoxing 集锦是 21.4 分钟长版本，不是 7 分钟版本。
