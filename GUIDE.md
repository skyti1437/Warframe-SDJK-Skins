# 第一个 SDJK 界面包

界面包 v2 可以重排聊天图片、交互卡和运维面板。两种插件共用同一份格式。只想给原卡换颜色、背景或角标时，继续用「卡片皮肤」的样式文件。下文要求面板里能看到带 v2 标记的「界面工坊」。

## 做一张自己的卡

先在「外观 → 界面工坊 v2 → 制作」打开卡片库。可以按名称或命令搜索所有分组，在同一个草稿中勾选「信条」和「终幕」。切换「轨道信标」与「象牙档案」观察示例。窄屏上展开「样式预览」。点「新建草稿」，再在「包信息」填显示名称、公开署名与许可。系统为这个草稿生成独立标识。

需要补充任务卡时，展开「添加卡片」，搜索「仲裁」，选好后点「添加所选」。原草稿的字段、主题和题图会保留。点「移除当前布局」只对草稿生效。剩余容量按当前包的文件数计算，界面包上限是 28 个文件。清单、主题各用一个名额，单卡、交互视图、面板和每幅题图各用一个。装满后可以按场景拆成多个包。

**51 条主指令有专用字段，另有一项通用正文。** 字段只在本次回复包含相应数据时生效。比如「赏金 地球」可重排任务与档位奖励，赏金一览沿用原有逻辑。按指令开关时，先留空「通用正文」，其他卡片会继续使用原来的排版。翻译等纯文字回复不经过图片布局。

## 先在模拟数据上试一张卡

1. 打开「外观」，展开「界面工坊」，切到「制作」。从「教程 → 打开练习草稿」也能得到一个只含裂隙和蹲点的项目。选「轨道信标」从行星分组开始，也可以用「象牙档案」从紧凑表格开始。
2. 把名称、作者、许可和标识换成自己的。标识可用 `my-sky-map`，只用小写英文字母、数字和短横线。插件按标识识别更新，两个作者应该使用不同标识。
3. 选「虚空裂隙」，展开「字段与组件」，选择派系，试试右对齐、显示字段名和改变列宽。在手机上检查两种明暗环境。用 90 条样本翻到最后一页，再选长名称、空结果、繁中和英文。
4. 导出 ZIP 可以先给另一台机器试用。草稿只在当前页面内，重载前请保存 ZIP。未安装和启用的草稿不会改变群里收到的回复。
5. 在安装端导入 ZIP，核对作者、版本、声明的资源、大小、作用范围和摘要。完成试排和确认安装后，在「已安装」中只勾选「虚空裂隙」并应用。发 `裂隙 -t` 看静态图，`裂隙 -w` 看同一查询的文字。
6. 若效果不合适，可用「撤销」回到上次配置。重置只解除界面包的绑定，原生皮肤设置仍在。移除会清除本包和撤销历史，请先导出需要保留的内容。

## 离线工具

使用 Python 3.10 或更高版本。工具只读本机样例，预览、校验和打包不需要服务器、机器人账号或计算服务。在套件根目录运行下列命令。安装依赖时可以使用本地已有的 Pillow 环境。

```sh
python3 -m pip install -r requirements.txt
python3 scripts/interface_pack.py catalog --route fissures
python3 scripts/interface_pack.py init my-map --card fissures --id my-sky-map --name 航图练习 --author 示例作者
python3 scripts/interface_pack.py check my-map --stress
python3 scripts/interface_pack.py preview my-map previews --lang zh --route fissures --case 90
python3 scripts/interface_pack.py build my-map my-map.zip
python3 scripts/interface_pack.py unpack my-map.zip my-map-copy
```

本例只创建一张裂隙图片卡。用 `--card tenet --card coda` 能创建两张。省略 `--id` 会生成独立标识，默认署名是「本地作者」。发布前请改成自己的署名。只有显式传入 `--example` 才按原版标识复原模板。

创建、预览、构建和还原都使用新路径，避免盖掉原稿。输出请放在项目目录外。输入错误时先核对报错中的文件和字段位置。已存在的目标会被保留。预览中途遇到布局错误时不会留下半套图片，改好可用原命令重试。`--template index` 从浅色模板开始。想检查繁中覆盖，用 `--lang tc --font 字体文件路径` 指定本机获许可的完整字库。默认使用简中子集和仅供繁中样例的预览子集，预览字重可能与安装端不同。两份字库分别保留[简中字库许可](fonts/OFL.txt)及[繁中预览字库许可](presentation/interfaces/OFL.txt)。聊天繁中图片仍需要插件原有的繁中语言与字体包。

下方两个 ZIP 可以在支持 v2 的运维面板中直接使用。每个 ZIP 旁有同内容的可编辑目录。

- [轨道信标](examples/orbital-beacon.zip) 和 [项目文件](examples/orbit/manifest.json)
- [象牙档案](examples/ivory-index.zip) 和 [项目文件](examples/index/manifest.json)

## 教程一　自己安排一张裂隙卡

在前一步创建的 `my-map` 中保留 `themes/main.json`，对照下面的内容编辑 `manifest.json` 和 `cards/fissures.json`。仅有这三个文件就能做一个只改变裂隙静态图的包。也可以在工坊中选择「只导出部分布局」，只勾选「虚空裂隙」，解开后改写这两个文件。

**`manifest.json`**

```json
{
  "skin_api": 2,
  "requires": "2.0",
  "id": "my-sky-map",
  "name": "航图练习",
  "author": "示例作者",
  "version": "1.0.0",
  "license": "GPL-3.0",
  "cards": ["fissures"],
  "views": [],
  "console": false,
  "assets": {}
}
```

**`cards/fissures.json`**

```json
{
  "route": "fissures",
  "page_size": 24,
  "layout": {
    "type": "stack",
    "children": [
      {"type": "heading", "decoration": "split"},
      {"type": "stats", "fields": ["count", "hard", "storm"]},
      {
        "type": "group", "by": "era", "mode": "timeline",
        "row": {
          "type": "stack",
          "children": [
            {"type": "row", "children": [
              {"type": "text", "field": "mission", "weight": 5, "style": "title"},
              {"type": "badge", "field": "tags", "weight": 4, "if_present": true},
              {"type": "countdown", "field": "remaining", "weight": 5, "align": "end", "tone": "accent"}
            ]},
            {"type": "row", "children": [
              {"type": "text", "field": "planet", "weight": 4, "tone": "muted"},
              {"type": "text", "field": "node", "weight": 6},
              {"type": "emblem", "field": "faction", "weight": 5, "align": "end"}
            ]}
          ]
        }
      }
    ]
  }
}
```

第一行写任务、模式和剩余时间。第二行写星区、节点和带文字的派系。纪元 `era` 已经在分组标题中，不能又放进明细。若想按行星分组，把 `by` 改成 `planet`，同时把明细里的 `planet` 改成 `era`。把 `mode` 换成 `orbit` 就能使用行星节点图。超过 7 组或单组超过 5 项时自动改用分组列表。星球是示意图，不代表精确轨道或游戏素材。

```sh
python3 scripts/interface_pack.py preview my-map long-names --lang en --route fissures --case long
python3 scripts/interface_pack.py preview my-map ninety --lang zh --route fissures --case 90
python3 scripts/interface_pack.py build my-map my-sky-map.zip
```

裂隙默认每页 36 条。上面的示例改成 24 条，90 条任务会得到 4 张图。预览报告列出每张图的宽、高、折行数和行数。卡片过高先调低 `page_size`，列太窄就提高相应字段的 `weight` 或把一行拆成两行。聊天静态图使用生成时的倒计时。重新查询才能得到新的剩余时间。

## 教程二　把节点接到蹲点视图

把清单里的 `views` 改成 `["fissure-watch"]`，再建下面的文件。重新打包，检查并安装，在启用范围里同时选择裂隙卡和蹲点视图。

**`views/fissure-watch.json`**

```json
{
  "view": "fissure-watch",
  "layout": "split",
  "group_by": "planet",
  "order": ["results", "filters", "watch"]
}
```

在支持视图的 WebChat 发 `裂隙`。点节点查看任务和派系。点「用同类条件筛选」只会填写筛选条件。再次确认之前可以改条件、取消选中或刷新。只有宿主判断会话允许推送时才能确认订阅。重复点击不会创建两份记录。切换布局不会代为取消已确认的订阅。静态图片没有按钮，普通聊天平台仍可使用文字指令。

不同视图按下面的块名排一次顺序，不能删除控件。布局可选 `stack`、`split`、`ledger`，窄屏时分栏回到单列。只有 `fissure-watch` 可以设置 `group_by`，支持 `none`、`era`、`planet` 和 `faction`。

| 文件名，省略 `views/` 与 `.json` | 必须各出现一次的块 | 可用插件 |
| --- | --- | --- |
| `fissure-watch` | `filters`、`results`、`watch` | 两版 |
| `loadout-compare` | `summary`、`controls`、`results` | 两版 |
| `query-board` | `summary`、`filters`、`results` | 虚空 |
| `player-tools` | `summary`、`tools` | 虚空 |
| `collection` | `tabs`、`summary`、`items` | 虚空 |
| `loadout-studio` | `summary`、`metrics`、`editor` | 虚空 |
| `expedition` | `controls`、`plan` | 虚空 |

跨版本使用时，界面工坊会列出本版跳过的视图。若整个包没有可用目标，就只能预览、编辑和导出。交互卡的快照以及能否查询、刷新、保存或发送提醒都由插件管理。

## 教程三　改变运维首页

清单设 `"console": true`，复制 [示例](examples/orbit/console/overview.json) 到 `console/overview.json`。在「制作」切换编辑目标为「运维面板」。先把待处理事项放到首位，再试侧栏和顶栏导航，在手机上确认恢复入口能找到。

| 设置 | 写法和作用 |
| --- | --- |
| `layout` | `focus` 首块突出，`columns` 分栏，`stack` 纵排 |
| `position` | `rail` 侧栏或 `top` 顶栏。手机沿用可滚动或折叠的宿主导航 |
| `home` | 完整排列 `health`、`activity`、`attention`、`shortcuts` |
| `navigation` | 按示例的 11 个页面重新排序，保留所有入口 |
| `shortcuts` | 从导航选择 1 至 6 项，保持顺序 |
| `details` | 数据页依次展示 `fresh`、`comm`、`ledger`、`reg`，也可调换四者顺序 |

预览用模拟区块，可以切换明暗、手机宽度以及概览和数据页。实际启用只移动现有控件，按钮授权、警告、数据操作和确认框仍然有效。首页「界面与恢复」可直达工坊。导入包不会启动后台任务。

## 选择需要的卡片

使用 `catalog` 查看完整目录。`fields` 是可以绑定的字段，`groups` 给出分组键，`stats` 是可用的页内统计。`page_size` 为 `null` 时保留宿主的分页。`scenarios` 列出可用样例。文件中的字段名固定，`--lang tc` 和 `--lang en` 可切换说明语言。

| 分组 | 创建参数 | 可用范围 |
| --- | --- | --- |
| 常用 | 省略 `--collection` 和 `--card` | 裂隙、时效、市场挂单、帮助、娜塔喀萨、通用正文，以及模板原有视图和面板 |
| 商店与轮换 | `--collection vendors` | 11 张。含言录使、信条、终幕、灵化、虚空商人、钢铁精华和每日特惠 |
| 任务与事件 | `--collection missions` | 20 张。含赏金详情、仲裁、钢铁侵袭、突击、执刑官、两种科研和活动 |
| 掉落与进度 | `--collection player` | 10 张。含遗物、开核桃建议、掉落、远征、缺件、精通和清单 |
| 交易与排行 | `--collection exchange` | 5 张。杜卡德排行、分类价格排行、紫卡挂单、紫卡比价和玄骸挂单 |

```sh
python3 scripts/interface_pack.py catalog --route coda --lang zh
python3 scripts/interface_pack.py init market-board --collection exchange --template index
python3 scripts/interface_pack.py check market-board --stress
python3 scripts/interface_pack.py preview market-board quotes --route wr --case long
python3 scripts/interface_pack.py build market-board market-board.zip
```

`check` 会在简中、繁中、英文各试排一次。加 `--stress` 可逐一检查每张卡支持的场景，包括长名称、缺失信息、过期货单和长列表。指定卡片不支持某场景时会列出可用选项。`native: true` 表示该场景由原生卡接手，对应页面不会生成模拟图片。只含交互或面板的包用 `check` 验证后，回到工坊预览。

宿主决定当次回复的顺序、提示、编号、查询权限和密语内容。交易相关卡片不能按卖家重新分组或修改单页数量。旧界面包可继续导入。把新卡片分享给别人前，请确认对方在卡片库能找到相关指令。

## 字段和组件速查

每张卡的根节点都是 `stack`，第一项必须是 `heading`。可再放一个 `stats` 和若干 `rule`。正文必须是一个 `group` 或 `repeat`，通用卡只用 `body`。分组键和明细中的字段合起来，必须恰好覆盖 `catalog` 列出的字段，不能重复或省略。下表列出常用模板。只需要通用图时，用 `cards/default.json` 中的 `body`，样式为 `plain`、`rows` 或 `index`，列数 1 至 2。纯文字指令保持文字。

| 路由 | 明细可见值 | 可分组 |
| --- | --- | --- |
| `fissures` | `era`、`mission`、`node`、`planet`、`tags`、`faction`、`remaining` | 纪元、任务、星区、派系 |
| `timers` | `section`、`name`、`phase`、`remaining` | `section` |
| `wm` | `number`、`seller`、`price`、`quantity`、`details`、`status`、`reputation` | 保留挂单与密语编号的原始顺序 |
| `help` | `section`、`command`、`description` | `section` |
| `natahgasa` | `offer`、`costs`、`limit` | 保留原货单顺序 |

- 明细值由插件整理为文本，最长 500 字符。`badge` 和 `text` 可用于任何字段。`countdown` 只接受 `remaining`，`emblem` 只接受 `faction` 或 `era`，文字始终保留。`label` 可显示字段名。`if_present` 只收起空值，表格保留列位。使用 `title`、`body`、`caption` 调字号，`start`、`center`、`end` 调对齐，`ink`、`muted`、`accent` 调颜色。
- `row` 横排、`stack` 纵排、`panel` 加底板、`grid` 做 1 至 4 列网格。子项比重 `weight` 取 1 至 16，`gap` 取 0 至 28。每个容器最多 8 个孩子，一条明细最多 40 个组件、5 层。
- 明细陈列方式支持 `list`、`timeline`、`tiles`、`table`、`orbit`。瓦片用 `columns` 设 1 至 3 列。表格的 `row` 下只能直接放字段。只有按 `planet` 分组才能使用 `orbit`。普通列表、分组和网格不会触发任何额外请求。
- 统计取当前页的 `count`。裂隙还可用 `hard` 和 `storm`，市场还可用 `ingame`。挂单、玩家进度和带编号的日程等卡片保留宿主页码。支持分页的卡片可设 `page_size` 为 12 至 90，最多 8 页。超出绘制限制会回退到原生处理，QQ 的回复数量限制仍适用。未启用对应卡片时使用原有排版，启用通用正文会覆盖其他可画图的回复。
- `themes/main.json` 同时声明浅色和深色，每套需有 `base`、`surface`、`ink`、`muted`、`accent` 五个六位十六进制颜色。文字对两种底色都要达到 4.5∶1。`card` 为 `light` 或 `dark`。`density` 为 `compact`、`normal` 或 `airy`。`corners` 为 `square`、`cut` 或 `soft`。`motion` 为 `none` 或 `brief`，浏览器的减少动效偏好优先。

## 资源与分享

题图使用单帧 PNG。示例路径为 `assets/signal.png`，在清单 `assets` 中写 `"signal": "自绘 · CC0"`，在 `heading` 中写 `"image": "signal"`。每张题图都须有对应的作者或来源及许可，并被至少一张卡引用。只使用有权分享的图片。导出会重新编码图片以清除元数据。图片本身的文字、署名和画面仍会随包一起分享，请在发布前亲自检查。

归档最多 1,500,000 字节和 28 个文件。单份 JSON 最多 32,768 字节，JSON 总计不超过 180,000 字节。最多 8 张 PNG，每张不超过 384,000 字节、宽高不超过 1024 像素，合计最多 2,097,152 像素。使用工坊或配套工具生成 ZIP。不要加顶层目录、系统文件、压缩包注释、软链接、外部地址、HTML、脚本或可执行文件。

工坊最多安装 6 个包。管理员检查后的确认只对当前内容有效，10 分钟后需重新检查。安装同标识的新包会解除旧绑定，核对后再应用。分享内容来自包内文件，工坊不导出聊天、群号、真实订阅、个人进度、本机路径、已有背景或氏族角标。摘要只能用来比较内容是否一致，不能代替对作者和来源的判断。
