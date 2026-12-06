# v5atlas

**V5 Atlas** 是 VEX V5 C++ / Python 中英双语离线桌面阅读器，采用 Material 3 Expressive 风格界面，收录 68 篇 C++ 文档、66 篇 Python 文档和 66 张本地配图。

发布者：**4c304af**。

A bilingual, offline Windows and macOS desktop reference for the VEX V5 C++ and Python APIs, with a Material 3 Expressive interface and automatic documentation synchronization.

[下载 Windows 和 macOS 版本](https://github.com/4c304af/VEX-V5-Atlas/releases/latest) · [官方 C++ API](https://api.vex.com/v5/home/cpp/index.html) · [官方 Python API](https://api.vex.com/v5/home/python/index.html) · [第三方内容说明](THIRD_PARTY_NOTICES.md)

![V5 Atlas 概览](docs/images/overview.png)

## 使用

在 [Releases](https://github.com/4c304af/VEX-V5-Atlas/releases) 下载当前 Windows 版本。关闭正在运行的旧版后，双击新版运行，无需管理员权限。首次启动不会在程序所在目录生成附带文件；文档资源、WebView2 缓存、收藏、偏好与错误日志统一保存在 `%LOCALAPPDATA%\V5 Atlas`。检测到程序旁的旧版 `.v5-atlas` 时，会复制其中的阅读配置与已下载文档；旧数据保留，新位置已有的数据不会被覆盖。无法读取的旧目录会跳过，不再阻止启动。当前用户数据目录或主要浏览器缓存目录不可写时，改用 `%LOCALAPPDATA%\V5 Atlas User` 并显示提示；原数据和权限保持不变。程序自更新时，仍需对可执行文件所在目录有写入权限。

运行平台为 Windows 10/11 x64，使用系统的 Microsoft Edge WebView2 Runtime。文档、搜索、示例、图片、字体和动画在本地运行；“文档更新”支持自动同步，也可手动核对，点击官方来源链接会打开系统浏览器。

快捷键 `Ctrl+K` 打开全文搜索。顶部可切换中文、English 和中英对照。中文为机器辅助翻译，并进行了术语统一和重点语义校订；英文原文随包保留。

在“偏好设置 → 外观”中可选择预设强调色，或用取色器、十六进制颜色值自由调色，实时预览并自动保存。强调色会随深浅主题调整文字与按钮对比度；可点击“恢复默认”还原。界面已精简宣传语和重复说明，并修复深色模式下标题、辅助文字与代码高亮的可读性。

### Python API（1.3.0）

左侧“Python API”是独立文档库，按传动系统、电机、主控器、遥控器、传感器、视觉设备、三线设备、气动装置、程序逻辑、MicroPython 库等分类浏览全部 66 篇官方 Python 文档。查阅 Python API 无需安装 Python 解释器。C++ API 保留独立入口；顶部“中 / EN / 对照”控制阅读语言，与编程语言分区分别选择。

全文搜索随当前 API 分区切换。Python 代码采用 Python 语法高亮并保持原文，支持复制、收藏、历史记录、离线内部链接及本地配图。收藏与历史可同时保存两种编程语言的文档，并显示对应语言标记。

Python 中文为机器辅助、术语统一及重点语义校订的参考译文，完整英文随包保留，尚未逐句人工审定。新增文档沿用双语文档包更新流程；含 Python 的文档包要求应用 1.3.0 或更新版本。首次升级建议下载新版程序，以获得完整分区界面和内置文档。

### macOS

Mac 版使用原生 AppKit 窗口与系统 WKWebView，通用程序同时包含 Apple Silicon（arm64）与 Intel（x86_64），最低 macOS 12。无需安装 Node.js、Python 或额外浏览器。

在 [Releases](https://github.com/4c304af/VEX-V5-Atlas/releases/latest) 下载 `V5-Atlas-1.2.1-macOS-universal.dmg`，打开后将 `V5 Atlas.app` 拖入“应用程序”。也可下载同页的应用 ZIP。

当前构建采用临时签名，尚未使用 Apple Developer ID 签名和公证。若 macOS 拦截打开，请在“系统设置 → 隐私与安全性”中允许此次打开；无需关闭系统安全保护。

`⌘K` 搜索，`⌘,` 打开设置，`⌘C / ⌘V / ⌘A` 使用系统编辑菜单。离线文档、中英对照、代码复制、收藏、历史、深色模式与调色均共用现有界面。应用和其所在目录保持只读；文档更新存储于 `~/Library/Application Support/V5 Atlas`，阅读偏好与缓存由 WebKit 保存在当前用户的 Library 中。

Mac 版支持经过哈希校验的双语文档包自动同步，以及官方原文变化核对。程序新版会显示“下载 Mac 新版”，由用户从项目发布页下载后替换应用；Windows 的可执行文件替换器不会在 Mac 上运行。

## 自动更新（1.1.0）

打开左侧“文档更新”，点击“立即同步并检查新版”，也可以保持默认的自动检查设置。

- **文档自动加入**：仓库工作流每小时检查官方 C++ / Python 索引和 Markdown。发现变化后，生成包含英文、中文、代码和图片的独立文档包。应用默认在启动时及每 6 小时检查更新，整包校验通过后切换文档库，新增页面立即进入搜索，无需重装。
- **中英同步**：新内容沿用构建阶段的翻译缓存、术语保护和重点语义校订规则，保留代码、链接及数字，新页面标题也会翻译。自动译文没有逐页人工复核，可随时与英文对照；翻译或校验失败时不会发布不完整的包。
- **程序自更新**：从本仓库最新正式 Release 下载新版，校验哈希与文件版本。就绪后导航栏显示“新版”，在更新页点击“重启并更新”完成替换，程序旁保留 `.previous` 旧版备份。1.0.2 及以前需先手动下载一次 1.1.0。
- **离线与恢复**：下载失败或取消时保留原文档；启动时发现快照损坏可退回上一份可用快照或内置文档。收藏、阅读记录和偏好独立保存。两个自动更新开关可分别关闭，更新使用系统代理设置。

文档包发布在 `documentation-latest` 预发布中，与程序正式版本分开。GitHub 定时调度、翻译及网络可能延迟，官方变化不会瞬间出现在应用中。无变化时跳过重复文档包下载。查阅、搜索和复制代码仍可离线使用。

English: The repository checks official C++ and Python documentation hourly and builds verified bilingual data packages. The app checks at startup and every six hours, adds new pages without reinstalling, and keeps existing documents on failure. Application updates are downloaded separately; choose **Restart and update** when ready. Both automatic checks can be disabled. New translations are machine-assisted with English retained for comparison.

![自动更新界面](docs/images/automatic-updates.png)

## 官方原文核对

在左侧打开“文档更新”，点击“立即检查”。应用通过系统代理设置连接 `api.vex.com`，读取官方 C++ / Python 索引及原始 Markdown，以内容哈希识别新增、修改与移除的页面。换行格式与 UTF-8 BOM 不会触发误报。

检查支持进度显示、取消、变化分类筛选和官方原文链接；结果保存在当前阅读配置中，断网仍可查看。读取失败的页面会标为未完成核对。逐页核对由手动触发，自动同步检查发布好的双语包。

变化清单对应官方英文内容。双语包生成后，自动同步将英文与中文一并加入本机文档库。每份快照都有独立核对基线，避免把旧结果误用于新内容。

![官方文档更新检查](docs/images/documentation-updates.png)

## 1.0.1 修复

- 修复内置 WebView2 托管组件被 .NET 当作远程程序集而拒绝加载的问题。
- 区分组件加载失败与运行时缺失，错误详情现在写入 `%LOCALAPPDATA%\V5 Atlas\V5Atlas-startup.log`。
- 将 Windows 打包命令切换到实际交付的原生启动器。
- 增加成品启动、断网阅读、搜索、代码复制、双语代码一致性和收藏重启持久化测试。

## 开发

前端使用 React、TypeScript、Vite、Motion 和 Prism。Windows 启动器使用 .NET Framework 与 Microsoft WebView2 WinForms SDK 1.0.2903.40。构建需要 Windows x64、Node.js 24、Python 3.10 或更高版本，以及 .NET Framework 4.8 的 C# 编译器。

```powershell
git clone https://github.com/4c304af/VEX-V5-Atlas.git
cd VEX-V5-Atlas
npm ci
npm run setup:windows
npm run package
```

`setup:windows` 从 Microsoft NuGet 下载固定版本的构建 SDK，校验 SHA-256 后解压到 `build/webview2/sdk`，不会安装系统软件。`package` 生成 `release/V5-Atlas-1.3.0-Windows-x64.exe` 、`release/SHA256SUMS.txt` 和独立文档包 `release/V5-Atlas-documents.zip`。

```powershell
npm run dev
npm run verify:docs
npm run test:desktop
npm run test:updates
npm run test:storage
npm run test:desktop-permissions
npm run test:auto-updates
npm run test:desktop-sync
npm test
npm run test:desktop-updates
```

界面测试使用 Microsoft Edge。桌面测试使用独立配置目录，`test:desktop-updates` 需要能够访问官方站点。仓库的 Windows 构建工作流会验证文档、测试更新核对逻辑并生成程序。

`npm run build` 会根据原始源文件生成规范化的更新核对基线；随后可用 `python tools/package_windows.py` 单独重新打包已构建的前端。

### 构建 macOS 版本

没有 Mac 时，可在 Windows 上运行 `npm run preview:mac`，访问 `http://127.0.0.1:5186` 交互预览 Mac 布局、离线阅读、搜索、深色模式和调色。页面标题标记为“Mac 界面预览”；此模式运行在本机浏览器中，不能验证 AppKit、系统 WebKit、原生菜单或安装包。

需要 macOS 12 或更高版本、Xcode Command Line Tools、Node.js 24 和 Python 3.10+。可在 Mac 上执行：

```sh
npm ci
npm run package:mac
npm run test:mac-core
npm run test:mac
```

生成 `build/macos/V5 Atlas.app`、`release/V5-Atlas-1.2.1-macOS-universal.dmg`、同名 ZIP 和 `release/macOS-SHA256SUMS.txt`。脚本分别编译两种架构、合并为通用程序并验证签名。Windows 无法本地编译 AppKit；仓库 `.github/workflows/macos.yml` 使用 macOS 运行器构建，并在 Apple Silicon 和 Intel 上对同一个 WKWebView 成品执行启动、离线搜索、剪贴板、双语代码、调色、收藏及完整进程重启测试，同时检查应用目录没有被改写。工作流还上传实际运行截图，便于在 Windows 上查看。

## 文档数据

- `sources/en/`：官方原始 Markdown，保留原始文件字节。
- `sources/manifest.json`：原始链接、快照日期和 SHA-256。
- `sources/editorial.json`：中文重点校订。
- `sources/translation-cache.json`：构建阶段使用的翻译缓存。
- `public/docs/`：应用使用的离线双语文档和图片。
- `desktop/`：Windows 启动器和原生更新检测。
- `desktop/macos/`：macOS 原生启动器、受限离线资源协议、剪贴板桥接和文档更新。

普通前端构建直接使用已提交的离线内容。重新生成文档时，先安装 `tools/requirements-docs.txt`，再依次执行 `tools/import_docs.py --refresh`、`tools/build_docs.py`、`tools/prepare_update_manifest.py`、`tools/verify_docs.py` 和 `tools/package_docs.py`。翻译请求仅发生在构建阶段。`.github/workflows/documentation.yml` 自动运行此流程、提交新内容并发布数据包；应用下载校验后的成品。

`test:auto-updates` 验证损坏包、目录穿越、翻译完整性、取消、快照恢复和实际程序替换；随后 `test:desktop-sync` 验证新增页面的桌面离线搜索和重启持久化。

这是独立制作的离线阅读器，非 VEX Robotics 官方产品。官方文档、代码示例、配图和商标的权利归原权利人所有，本仓库没有对第三方内容重新授予许可。详细来源与依赖说明见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。


## 赛事规则分区

左侧“赛事规则”收录 2026–2027 Override v2.1。首页仅展示 12 个章节入口；进入章节后，先看章节导读及得分判定、专项规则、安全规则等分类，再进入该分类的编号条款。分区导航、面包屑和返回按钮保持章节层级，上一条/下一条只在当前分类内跳转。155 条规则和 12 篇导读支持全局或章内搜索、收藏、中英对照，以及 144 页官方原页图像；官方 PDF 也随程序保存在离线资源中。

中文为 Codex 撰写的**条款要点译解，非逐句全文翻译**。英文提取正文及官方原页保留完整细则、图表与违规备注，赛事判定以官方手册和官方 Q&A 为准。当前规则快照发布于 2026-10-08，不含实时 Q&A；规则快照随程序版本更新，API 文档包的自动同步不修改赛事赛季。

维护规则：安装 `tools/requirements-rules.txt`，执行 `python tools/build_rules.py` 和 `python tools/verify_rules.py`。`sources/rules-manifest.json` 固定官方 PDF 哈希，`sources/rules-editorial.txt` 保存中文要点；源文件发生变化时导入会停止，需先重新审核译解和章节边界。

Python 维护：运行 `python tools/import_python.py --refresh` 导入官方源文件，再运行 `python tools/build_docs.py --python` 构建新增分区。`sources/python-manifest.json` 保存来源与哈希，`sources/python-translation-cache.json` 保存可离线复现的译文，`sources/python-editorial.json` 保存重点语义校订。常规构建使用已提交的成品与缓存，无需安装或运行翻译模型。新增未缓存内容无法完整翻译时，更新构建会失败并保留原发布包。
