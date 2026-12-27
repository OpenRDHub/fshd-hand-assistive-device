# 共建与贡献指南（CONTRIBUTING）

欢迎参与 **OpenHandAid（KhUB 罕见病开源社区）** 共建。为了让多个团队和个人能够安心、体面、长期地协作，请遵循以下规范。

> 📘 **动手前强烈建议先读 2 分钟**：[`docs/ip-and-attribution-guide.md`](docs/ip-and-attribution-guide.md)（《版本继承、开源许可与署名避坑指南》——讲清何时只需署名、何时必须书面授权、不能“洗协议”及冲突处理 4 步）。

---

## 一、核心原则

1. **官方唯一主仓**：`https://github.com/OpenRDHub/fshd-hand-assistive-device`（IP 托管于天工开物开源基金会）。个人仓库仅作个人探索或历史归档，不作为社区最新状态口径。
2. **地契式自治**：每个团队在 `solutions/<YYYY-MM>-<team>-<name>/` 下拥有自主维护权（通过 `.github/CODEOWNERS` 登记）；主线 `models/`、根文档与协议区由社区 PM 与治理顾问双审。
3. **先确认授权与隐私，再公开**：
   - 未获全体作者/机构书面同意前，**不得将内部交付件、企业通用算法/工具或他人未授权成果提交至本仓库**；
   - **隐私红线**：患者姓名、手机号、微信号、住址、病历截图不得入库；测试影像须无露脸或已取得当事人明确同意，且注意避开电脑桌面/家庭环境等意外隐私。
4. **多层许可清晰**：主线模型/文档为 **CC BY-NC 4.0**；`scripts/` 与工作流为 **MIT**；独立子方案/衍生仓库可单标其协议（如 MIT / Apache-2.0 / GPL / CERN-OHL / CC BY-NC 4.0）；商业用途与品牌使用须另行书面授权。

---

## 二、提交新方案或改动的三种方式

- **方式 A（最简单，网页直传）**：右上角 Fork → 在 `solutions/` 新建目录上传 `README.md`（带下方 frontmatter）与文件 → 发起 PR。
- **方式 B（Git 命令行）**：Clone → 新建分支 → 修改/新增 `solutions/<YYYY-MM>-<team>-<name>/` → 提 PR（CI 会自动运行 `scripts/validate_solutions.py` 校验格式与红线）。
- **方式 C（体量 > 200 MB / 独立技术路线）**：单独建仓（如主动机电康复路线），仅在本仓 `solutions/links.json`（通过 [「提交成果 / 登记外部项目」Issue](issues/new/choose)）登记链接。

---

## 三、`solutions/<YYYY-MM>-<team>-<name>/README.md` 必填 frontmatter

`README.md` 顶部的 YAML 头会被自动化脚本读取并渲染到首页「共建方案总览」表：

```yaml
---
team: 你的团队或个人名称
solution: 方案名称
status: 原型开发中        # 构思中 / 设计中 / 原型开发中 / 测试中 / 可用 / 已归档 / 已迁出
license: CC BY-NC 4.0     # 如独立软件代码可填 MIT / GPL-3.0 / Apache-2.0 等
summary: 一句话说明解决什么问题
repo: https://...         # 可选：如另有独立仓库请填写
demo: https://...         # 可选：在线演示链接
---
```

同时请在正文附上 **3 行「继承声明」** 与 **四项贡献声明**（起始文件与版本基线、实际作者与贡献范围、独立改动与打印/测试记录、全体贡献者授权公开与隐私确认）；详见 [`solutions/_template/README.md`](solutions/_template/README.md) 与 [`docs/ip-and-attribution-guide.md`](docs/ip-and-attribution-guide.md)。

---

## 四、语言与 i18n 规范（Engineering English + Chinese Single Source of Truth）

为了保持 GitHub 工程体验整洁、同时避免双语翻译漂移导致的法律/医学/署名歧义，本仓库采用 **「工程层英文 + 文档层中文主源」**：

| 场景 | 语言规范 | 示例 |
|---|---|---|
| **分支名** | 全英文小写连字符 | `feat/silicone-pad`、`docs/update-bom`、`fix/link-check` |
| **Commit 标题 & PR 标题** | **英文 Conventional Commits** | `feat: add wide finger-ring concept`、`docs: clarify v3.0 weight` |
| **文件 / 目录 / YAML & JSON 字段** | 全英文小写连字符（历史切片名除外） | `solutions/2026-12-team-ring/README.md` |
| **PR 正文 / Issue 讨论** | 中文或英文均可 | 给中文共建者看清楚细节 |
| **文档正文（主源）** | **中文为唯一真源（Single Source of Truth）** | 如中英文有差异，以中文为准 |
| **英文门面** | 仅维护精简 [`README.en.md`](README.en.md) | 暂不做全仓逐文件翻译，防版本漂移 |

**固定术语对照**（避免跨文档乱译）：

| 中文 | English |
|---|---|
| 辅具（日常辅助器具） | assistive device |
| 非医疗器械 | not a medical device |
| 人体测量学 | anthropometry |
| Khub 罕见病开源社区 | Khub Rare Disease Open Source Community |
| 天工开物开源基金会 | Tiangong Kaiwu Open Source Foundation |
| 署名-非商业性使用 4.0 | CC BY-NC 4.0 |

---

## 五、搬运历史文件、署名与对外传播

1. **搬运已开源文件须守 TASL 四要素**：保留名称（Title）、原作者（Author）、原链接/提交（Source）、协议与是否修改（License），并在 [`NOTICE.md`](NOTICE.md) 登记。推荐使用 `git commit --author="..."` 保留原作者 Git 署名。
2. **对外发稿规则**：撰写公众号、采访、BP、比赛材料或 PPT 涉及项目全貌或他人成果时，请统一引用 [`CONTRIBUTORS.md`](CONTRIBUTORS.md)；涉及具体合作方贡献的，**建议至少提前 3 个工作日**送相关方书面确认署名文本。
3. **角色边界**：身兼「个人 / 外部团队负责人」与「社区共建者」双重身份时，请在对外沟通、发布与商务对接中明确说明当前代表的身份，避免混淆。
