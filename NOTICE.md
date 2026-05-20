# 第三方与历史资产来源说明（NOTICE · TASL 溯源）

本文件用于遵守 **CC BY-NC 4.0** 署名条款，记录本仓库中从公开渠道迁入或衍生的资产来源（**T**itle 名称 · **A**uthor 原作者 · **S**ource 来源 · **L**icense 许可与是否修改）。

| 资产路径 | 名称 | 原作者 / 发布方 | 来源链接 / 提交 | 许可与修改说明 |
|---|---|---|---|---|
| `models/stl/*.stl`、`models/bambu-studio/openhandaid-public-v1.3mf` | OpenHandAid 公版 3D 模型（4 个 STL + 1 个 3MF） | 孙大卫（`Amasun`）、陈嘉琪、蒲新仪；Khub 罕见病开源社区 | [MakerWorld 模型页](https://makerworld.com.cn/zh/models/2005480-kai-yuan-shou-zhan-fu-zhu-shou-tao) · [`open-hand-aid@6542223`](https://github.com/Amasun93/open-hand-aid/commit/6542223) | CC BY-NC 4.0；几何内容未修改（统一使用 LF 换行） |
| `models/bambu-studio/profiles/*.3mf` | 拓竹切片配置件（`thumb.3mf`、`手指.3mf`、`手指-tpu.3mf`、`绑带部分.3mf`） | OpenHandAid 早期研发与社区打印协作方（具体逐件作者待核） | Khub 社区公开资料包 | CC BY-NC 4.0；未修改 |
| `docs/images/slicing-dual-plate-toolpath-v1.png`、`slicing-dual-plate-annotated-v2.png` | 双盘排布切片刀路图与结构标注图 | 孙大卫（`Amasun`） | [`open-hand-aid@d6a26c2`](https://github.com/Amasun93/open-hand-aid/commit/d6a26c2) | CC BY-NC 4.0；未修改（经人工核查不含人物肖像或隐私信息） |
| `docs/print-settings.md`、`docs/bom.md`、`docs/assembly-guide.md`、`docs/usage-and-safety.md` | 通用打印参数、物料清单、组装框架与安全边界 | 孙大卫（`Amasun`）及 Khub 社区整理 | [`open-hand-aid@6542223`](https://github.com/Amasun93/open-hand-aid/commit/6542223) / [`d6a26c2`](https://github.com/Amasun93/open-hand-aid/commit/d6a26c2) | CC BY-NC 4.0；**已修改**（移除具体电商店铺直链，改为通用采购规格与社区中立口径） |
| `scripts/`、`.github/workflows/`、原 `solutions/links.json` | 方案索引自动化骨架 | `ergou-yu`（OpenRDHub） | [`fshd-hand-assistive-device@a29aa93`](https://github.com/OpenRDHub/fshd-hand-assistive-device/commit/a29aa93) | MIT；**已修改**（增加 `_template` 排除、修复相对链接、新增校验脚本与 `license` 字段） |

> 如发现任何来源标注遗漏或需补充作者信息，请通过 [「署名更正 / 贡献补充」Issue](issues/new/choose) 联系维护者。
