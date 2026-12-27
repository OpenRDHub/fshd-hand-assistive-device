# 打印参数（基线 v3.0 / 公版切片工程）

当前参数来自公开版 `openhandaid-public-v1.3mf` 切片工程与 MakerWorld 模型页（来源与许可详见 [`NOTICE.md`](../NOTICE.md)）。

## 推荐配置

| 参数 | 推荐值 |
|---|---|
| 切片工程 | `models/bambu-studio/openhandaid-public-v1.3mf` |
| 喷嘴与热床 | `0.4 mm` 喷嘴 · `256 × 256 mm` 纹理 PEI 热床 |
| 层高 | `0.20 mm` |
| 墙数 | `2` |
| 填充 | `15%`（网格） |
| 支撑设置 | 零支撑直打（盘 01 底部自动裙边 Brim 防翘） |
| 预计打印时间 | 约 `2.3 小时`（`2h 16m`，盘 01 约 55 分钟 + 盘 02 约 1 小时 21 分钟） |
| 双料总重 | 约 `30.6 g`（PETG `14.3 g` + TPU 95A `16.3 g`，含裙边估算；成品佩戴净重待电子秤实称核实） |

## 双盘排布与切片路径参考

![OpenHandAid 3D 打印双盘排布与切片刀路预览](images/slicing-dual-plate-toolpath-v1.png)

![双盘切片排盘与结构层次标注图](images/slicing-dual-plate-annotated-v2.png)

## 分盘材料

| 盘号与材料 | 包含件 | 估算消耗与耗时 |
|---|---|---|
| 盘 01 · PETG | 关节指环、掌背汇流锚盘、拇指/侧边绑带固定件（`finger.stl`、`strap-holder-v2.stl`、`strap-holder-thumb-v2.stl`） | 12 件 · 103 层 · 约 14.3 g · 约 55 分钟 |
| 盘 02 · TPU 95A | 镂空掌背固定板（`hand-heated-part.stl`，含弹力带过线拱桥与魔术贴穿槽，可热风轻度塑形贴合手背） | 1 件 · 40 层 · 约 16.3 g · 约 1 小时 21 分钟 |

## 欢迎补充

欢迎志愿者提交 **OrcaSlicer / PrusaSlicer / Cura** 切片配置及不同耗材品牌实测参数（含失败记录），通过 [「打印与试戴反馈」Issue](../issues/new/choose) 或 `solutions/` PR 提交。
