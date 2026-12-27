# 方案共建指南 · Solutions

本目录采用 **「团队地契式共建」**：每个团队在自己的 `solutions/<YYYY-MM>-<team>-<name>/` 子目录内自主维护，通过 `.github/CODEOWNERS` 登记所有权，社区维护者统一守住授权、署名与隐私红线。

> 💡 **黑客松赛期已过，本目录现为长期社区共建区。** 如你更希望独立维护仓库（例如体量 > 200 MB、或采用主动机电等不同技术路线），请通过 [「登记独立仓库 / 衍生项目」Issue](../issues/new/choose) 登记到 `solutions/links.json`，同样会出现在首页总览表中。

## 目录规范

```text
solutions/
├── links.json                         ← 独立仓库 / 外部衍生项目登记表
├── _template/                         ← 新方案模板（自动索引脚本会跳过 _ 开头目录）
└── <YYYY-MM>-<team>-<name>/           ← 各团队自建目录（经本人确认后由团队自己提 PR）
    ├── README.md                      ← 必须，开头带下方 YAML frontmatter
    ├── CHANGELOG.md                   ← 改动记录
    └── models/ / src/ / docs/
```

## `README.md` 开头必填 YAML frontmatter

```yaml
---
team: 你的团队或个人名称
solution: 方案名称
status: 原型开发中        # 构思中 / 设计中 / 原型开发中 / 测试中 / 可用 / 已归档 / 已迁出
license: CC BY-NC 4.0     # 主线模型推荐 CC BY-NC 4.0；独立软件代码可选 MIT / Apache-2.0 / GPL 等
summary: 一句话说明解决什么问题
repo: https://...         # 可选：另有独立仓库时填写
demo: https://...         # 可选：在线演示链接
---
```

> **协议说明**：`CC BY-NC 4.0` 禁止未经授权的商业用途（不属严格 OSI 开源协议）；如果某子方案是**纯软件代码或独立黑客松作品**，欢迎明确标出其 `MIT` / `Apache-2.0` / `GPL-3.0` 等 OSI 协议，勿与主线协议混淆。

## 共建四条红线

> 详细判定表与「继承声明」模板见 [`../docs/ip-and-attribution-guide.md`](../docs/ip-and-attribution-guide.md)。

1. **自主权与边界**：各队只改自己目录；涉及 `models/`、`CONTRIBUTORS.md`、`LICENSE` 等共享区须经双审。
2. **先确认再公开**：未经全体贡献者书面同意的内部交付件、企业通用算法/工具不得入库。
3. **隐私红线**：患者姓名、手机号、微信号、病历、未授权肖像及具体电商店铺直链不得入库。
4. **医疗边界**：未验证原型不得包装为诊疗工具。
