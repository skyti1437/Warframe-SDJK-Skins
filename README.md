# SDJK 卡片皮肤与界面工坊

给 Warframe 助手换一套聊天卡片，或自己设计整套界面。使用[经典版](https://github.com/skyti1437/Warframe-SDJK-Bot)的玩家可以保留原来的指令、面板和订阅，只导入喜欢的卡片皮肤。[虚空版](https://github.com/skyti1437/Warframe-SDJK-Void)已内置下面三套排版，在「外观」中直接切换即可。

## 同一条指令，三种排版

以下是用同一组模拟任务发送 `裂隙 钢铁` 得到的卡片。点图看大图，点名称下载皮肤 ZIP。需要支持「卡片皮肤」的插件版本。

| [星图 Atlas](https://github.com/skyti1437/Warframe-SDJK-Skins/releases/download/skin-atlas-v1.0.0/skin-atlas-1.0.0.zip) | [虚空 Void](https://github.com/skyti1437/Warframe-SDJK-Skins/releases/download/skin-void-v1.0.0/skin-void-1.0.0.zip) | [分色 Prism](https://github.com/skyti1437/Warframe-SDJK-Skins/releases/download/skin-prism-v1.0.0/skin-prism-1.0.0.zip) |
| --- | --- | --- |
| 星海配色，按区块看概况 | 星辉配色，按纪元分组 | 深空蓝配色，突出派系和剩余时间 |
| ![星图裂隙卡](previews/atlas.png) | ![虚空裂隙卡](previews/void.png) | ![分色裂隙卡](previews/prism.png) |

## 第一次安装

1. 在 AstrBot 的插件运维面板打开「外观 → 卡片皮肤」。如果没有这个入口，先核对所用插件版本。
2. 在上表点击皮肤名称，下载对应的 ZIP。保留原文件名和内容。无需克隆整个仓库或安装脚本。
3. 在面板选中对应皮肤，点「导入 ZIP」。插件按内置清单核对版本、归档和成员。
4. 用「30 条裂隙」检查派系列与长表，再用「时效」检查分区。点击「应用」并在聊天中发 `裂隙 -t` 看结果。

想回到原版时选择默认排版并应用。卸载正在使用的扩展会退回默认排版。存在上一份已校验版本时可以回滚。每套排版保留自己的配色，上传的背景和右下角角标在本实例内共用。

## 朋友发来一个样式文件

| 文件 | 在哪里打开 | 需要准备什么 |
| --- | --- | --- |
| 界面包 v2 ZIP | 外观 → 界面工坊 → 导入 ZIP | 先检查、安装，再选应用范围 |
| 上表的皮肤 ZIP | 外观 → 卡片皮肤 → 导入 ZIP | 与插件清单匹配的基础皮肤 |
| 样式 JSON | 外观 → 卡片皮肤 → 导入样式 | 预先装好对应排版 |
| 样式 ZIP | 外观 → 卡片皮肤 → 导入样式 | 可随文件一起导入通过清单校验的基础皮肤 |
| 繁中、字体或百科 ZIP | 维护 → 资源包与离线导入 | 从[语言和资源仓](https://github.com/skyti1437/Warframe-SDJK-Assets/releases)选择面板指定的版本 |

分享样式前可调整配色、行距与署名。导出时会排除上传的背景和角标，默认也不带署名。下载链接只用一次，超过 90 秒请重新导出。星图、虚空、分色可跨插件分享。内置默认样式会对应到接收方的经典排版，分享前请预览。

## 制作和分享界面包

| 起点 | 在「外观 → 界面工坊」导入 | 打开源码 |
| --- | --- | --- |
| 轨道信标 | [行星节点、时间轴和侧栏](examples/orbital-beacon.zip) | [编辑项目](examples/orbit/) |
| 象牙档案 | [浅色表格、索引和分栏](examples/ivory-index.zip) | [编辑项目](examples/index/) |

先导入 ZIP 看模拟数据，通过复核后再选应用范围。也可以直接打开工坊的「教程」开始练习。没有 v2 入口的版本请使用原有基础皮肤。界面包使用独立的格式和标识，原有三套皮肤继续按照清单验证。

[制作教程](GUIDE.md)包含从零写一张卡、接入节点筛选、调整运维面板的完整示例。安装 Python 3.10+ 和 `requirements.txt` 里的依赖后，运行 `python3 scripts/interface_pack.py check examples/orbit` 就能在本机试排三种语言。随工具附带的[简中字库](fonts/OFL.txt)与[繁中预览子集](presentation/interfaces/OFL.txt)均以 SIL OFL 1.1 许可提供。

## 从空白草稿开始

在「外观 → 界面工坊 v2 → 制作」搜索卡片，跨分组多选，再点「新建草稿」。51 条主指令提供专用字段，其他可绘制回复可以选用通用正文。想只改轮换时，勾选信条和终幕即可。翻译等纯文字回复保留原样。

离线创作可以先运行以下命令。更多选项、样例和常见错误见[制作教程](GUIDE.md)。

```sh
python3 scripts/interface_pack.py catalog --route tenet
python3 scripts/interface_pack.py init my-shop --card tenet --card coda --template index
python3 scripts/interface_pack.py check my-shop --stress
python3 scripts/interface_pack.py build my-shop my-shop.zip
```

## 核对来源

[清单](manifest.json)列出每个包和文件的 SHA-256。请用完整源码、Python 3.10+ 和 Pillow 执行下列命令，核对三个 ZIP 是否能由 `skins/` 中的源文件重新生成。

```sh
python scripts/skin_packages.py --verify
```

代码遵守 [LICENSE](LICENSE)。游戏图片和名称的权利归 Digital Extremes，详见[素材说明](skins/CREDITS.md)。本项目为非商业粉丝作品。
