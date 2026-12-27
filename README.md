# OpenHandAid · 开源 3D 打印手部伸展辅助手套

面向 **FSHD（面肩肱型肌营养不良）、CMT（腓骨肌萎缩症）、MG（重症肌无力）、ALS** 等手部肌肉萎缩病友的开源 3D 打印手部力量辅具：通过 3D 打印骨架、魔术贴固定与弹力辅助，降低拿杯、拿碗、拿筷子、打字等日常轻量动作的难度。

`当前公开基线：v3.0` · `协议：CC BY-NC 4.0` · `IP 托管：天工开物开源基金会` · `定位：日常辅具（非医疗器械）`

**[下载模型去打印](models/README.md)** · **[参与方案共建](solutions/README.md)** · **[查看统一署名](CONTRIBUTORS.md)** · **[反馈问题 / 署名补充](issues/new/choose)** · **[English](#english-summary)**

> [!WARNING]
> **安全边界与免责声明**：本设备**不是医疗器械**，不能让萎缩的肌肉恢复功能，也不替代医生、康复师或专业治疗建议。皮肤破损、明显疼痛麻木、严重痉挛、近期手部手术或医嘱不建议佩戴外部辅具者，请勿自行尝试；首次佩戴建议有人协助，出现疼痛、麻木或勒痕请立即停用。详见 [`docs/usage-and-safety.md`](docs/usage-and-safety.md)。

---

## 一、我是谁 → 去哪看

| 你的身份 | 推荐入口 |
|---|---|
| **病友 / 家属** | 阅读 [使用与安全边界](docs/usage-and-safety.md) · 提交 [打印与试戴反馈](issues/new/choose)（请勿含姓名/手机号/病历/未打码照片） |
| **3D 打印志愿者** | 打开 [`models/`](models/README.md) · [打印参数](docs/print-settings.md) · [通用 BOM](docs/bom.md) · [组装说明](docs/assembly-guide.md) |
| **研发 / 高校共建团队** | 阅读 [`solutions/` 共建指南](solutions/README.md)、[`CONTRIBUTING.md`](CONTRIBUTING.md) 与 [继承与授权避坑指南](docs/ip-and-attribution-guide.md)，在独立目录提 PR 自主维护 |
| **企业 / 公益 / 媒体伙伴** | 查看 [`CONTRIBUTORS.md`](CONTRIBUTORS.md)（统一署名口径）· [`NOTICE.md`](NOTICE.md) · [`LICENSE`](LICENSE)（商用与合作边界） |

---

## 二、当前公开基线（v3.0）

- **能做什么**：手指伸展辅助、手掌支撑、轻量抓握与夹取（拿杯 / 拿碗 / 拿筷子 / 打字）
- **实测规格**：展开角度 `60°–80°`｜指腹防滑硅胶垫｜关节圆角｜当前聚焦成人款
- **重量口径**：双盘切片耗材约 `30.6 g`（PETG `14.3 g` + TPU 95A `16.3 g`，待按具体切片参数复核）；成品佩戴净重待电子秤实称（旧版文档曾记 `≤25 g`）
- **打印参数**：`0.20 mm` 层高 · `2` 墙 · `15%` 填充 · 零支撑 · 约 `2.3 h`（PETG + TPU 95A）
- **通用 BOM**：`M3 × 5 mm` 螺丝、勾毛同体魔术贴（`2 cm` / `0.5 cm`）、橡胶圈、3D 打印件一套（材料参考成本约 **30 元级**）
- **当前诚实痛点（欢迎攻关！）**：
  1. 连续佩戴约 **45 分钟**后部分病友可能出现勒痕或压痛；
  2. 部分用户**单手独立穿脱**仍需家人协助；
  3. 普通橡胶圈反复拉伸后易**松弛衰减**；
  4. 缺少面向不同手型的低门槛测量与复现图文。

![OpenHandAid 3D 打印双盘排布与切片刀路预览](docs/images/slicing-dual-plate-toolpath-v1.png)

> 完整模型清单见 [`models/README.md`](models/README.md)（4 个 STL + `openhandaid-public-v1.3mf` + 4 个拓竹分件配置），也可前往 [MakerWorld 模型页](https://makerworld.com.cn/zh/models/2005480-kai-yuan-shou-zhan-fu-zhu-shou-tao) 下载。

---

## 三、版本演进（简表）

| 公开版 | 重点 | 成果 | 主要局限 |
|---|---|---|---|
| `v1.0` | 方向验证（柔性 TPU + 劳保手套改装） | 验证「弹性辅助而非强制矫正」可行 | 压迫感、闷热、固定性一般 |
| `v2.0` | 面向日常使用（透气 TPU + PETG 指套、关节联动） | 伸展效果与发力稳定性提升 | 局部夹肉、指套摩擦不足 |
| **`v3.0`** | 真实佩戴体验重构（镂空网格 + 快拆卡扣） | 舒适度与可用性改善，**当前官方基线** | 久戴压痕、独立穿脱、弹力衰减 |

> 历史会议中曾并行使用「第一代～第六代」内部代次；完整对照表与第六代最新状态见 [`VERSIONS.md`](VERSIONS.md)。

---

## 四、共建方案总览（自动生成）

> 各共建团队请通过 PR 在 `solutions/<YYYY-MM>-<team>-<name>/` 下维护自己的方案，并用 `CODEOWNERS` 登记维护权。本表由脚本自动从 `solutions/*/README.md` 与 `solutions/links.json` 汇总生成。

<!-- SOLUTIONS_INDEX_START -->
> 暂无已合入方案。欢迎查阅 [solutions/ 共建指南](solutions/README.md) 提交新方案，或通过 [Issue](issues/new/choose) 登记独立仓库链接。
<!-- SOLUTIONS_INDEX_END -->

---

## 五、开源协议、定价与合作边界

- **多层许可**：主线硬件模型、切片配置与通用文档采用 **CC BY-NC 4.0（署名-非商业性使用）**；`scripts/` 与工作流适用 **MIT**；`solutions/` 下的独立方案或外部仓库可单独声明其适用协议；**「KhUB」「OpenHandAid」品牌名称与 Logo 不随图纸默认开源**。详见 [`LICENSE`](LICENSE)、[`NOTICE.md`](NOTICE.md) 与 [**《版本继承、开源许可与署名避坑指南》**](docs/ip-and-attribution-guide.md)。
- **商用与企业合作**：代工售卖、开源硬件套件销售及收费服务不在 CC BY-NC 4.0 覆盖内，须另行签署书面协议；企业通用算法与工程工具可与公益开源部分清晰区隔。
- **公益定价原则**：不采用市场定价，以**实际成本（材料 / 打印 / 运输）+ 合理劳务补贴**为基础进行公益互助成本分摊（仅适用于已明确授权的公版模型；涉及第三方新增贡献的，须另行书面确认适用范围），优先由罕见病患者家庭成员或居家照顾者参与对接打印、组装与反馈整理。

---

## 六、贡献者与生态入口

- **统一署名口径**：所有核心参与者、分阶段研发贡献方、工程支持及合作方标准介绍见 [`CONTRIBUTORS.md`](CONTRIBUTORS.md)（对外发稿请统一引用本文件，涉及具体合作方成果建议提前 3 个工作日确认署名）。
- **社区组织与资料库**：[OpenRDHub](https://github.com/OpenRDHub) · [community](https://github.com/OpenRDHub/community) · [天工开物开源基金会](https://chancefoundation.org.cn)
- **早期原型历史归档**：[`Amasun93/open-hand-aid`](https://github.com/Amasun93/open-hand-aid)（早期创客原型与历史记录归档，非社区官方持续迭代主仓）
- **独立衍生项目**：交大与清华附中学生团队主动机电康复路线（借鉴病友需求，独立技术路线，不占用本仓主线版本号；*独立仓库链接待核*）

---

## English Summary

**OpenHandAid** is an open 3D-printed hand-extension assistive device initiated by **Khub Rare Disease Open Source Community (`OpenRDHub`)** for people living with FSHD, CMT, MG, ALS, and related hand-muscle weakness.

- **Not a medical device**: designed to lower the effort of everyday lightweight tasks, not to replace medical or rehabilitation advice.
- **License & IP stewardship**: main hardware models and documentation are under **CC BY-NC 4.0** (non-commercial, attribution required; commercial use requires separate written authorization). Automation scripts are **MIT**. Sub-solutions may specify their own licenses. Public v3.0 assets are held in stewardship by the Tiangong Kaiwu Open Source Foundation.
- **Primary language**: documentation is maintained in Chinese as the single source of truth. Please see [`models/`](models/README.md), [`CONTRIBUTORS.md`](CONTRIBUTORS.md), [`NOTICE.md`](NOTICE.md), and [`CONTRIBUTING.md`](CONTRIBUTING.md).
