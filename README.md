# PortalStation

一个可本地双击打开的导航页 + 文档浏览页，无需服务器。

## 文件说明

根目录（双击即用 / 日常编辑）：
- `login.html` —— 登录页（输入 `setting.js` 里的密码后进入 main）
- `main.html` —— 导航页入口（书签、搜索、壁纸、主题；直接打开会跳回登录页）
- `docs.html` —— 文档浏览页（左侧大纲 + 右侧 Markdown 正文）
- `style-base.css` —— 通用样式框架：配色、排版、卡片、按钮、毛玻璃、按钮组。改配色/字号/间距优先动这里
- `data.js` —— 书签数据（`window.NAV_DATA`），直接编辑
- `setting.js` —— 页面设置（`window.NAV_SETTING`）：`name` 用户名、`style` 主题（`dark`/`light`）、`password` 登录密码
- `update_js_data.py` —— 一键更新壁纸清单和文档数据
- `README.md` —— 本说明

按职责分层：
- `storage/` —— 运行时数据快照，脚本生成，勿手改（`wallpaper.js` 壁纸清单、`documents.js` 文档数据）
- `lib/` —— 第三方库，勿手改：`marked.umd.js`（Markdown，v18.3.0）、`mermaid8.js`（流程图，v8.14.0）、`katex/`（公式，v0.16.11 + 20 个字体）
- `documents/` —— 存放 Markdown 文档（`prompt.md` 被排除，不作为浏览内容），直接编辑
- `wallpapers/` —— 存放壁纸图片，直接编辑
- `test/` —— `style-base.css` 的空白测试页

## 日常操作

- 改书签：编辑 `data.js`，刷新页面
- 改用户名/主题/密码：编辑 `setting.js`，刷新页面
- 加壁纸：图片丢进 `wallpapers/`，运行 `python3 update_js_data.py`
- 加文档：`.md` 文件放进 `documents/`，运行 `python3 update_js_data.py`

## 关键约定（新页面照此分层）

- 跨页面通用的（变量、重置、卡片、按钮、毛玻璃、按钮组）放 `style-base.css`
- 与具体页面结构/数据绑定的布局放各 html 的内联 `<style>`
- 浏览器 `file://` 下 JS 读不了同目录文件，所以文件夹清单/文档内容都由 `update_js_data.py` 预先写进 js。改了文件必须重跑脚本

## 注意

- 主题切换只改当前页显示，不写回 `setting.js`；要永久改变主题请编辑该文件
- 文档页的 Markdown 由本地 `marked.umd.js` 渲染，支持完整 CommonMark/GFM（含表格、图片、任务列表等）；标题锚点、新窗口链接、mermaid 图表、KaTeX 公式都在 `docs.html` 里做后处理
- mermaid 用 ```mermaid 围栏；数学公式用 `$行内$` 和 `$$块级$$`。所有库都是本地文件，离线可用
- 文档按最后修改时间倒序排列（越近越靠前），时间由脚本写入
- 登录是纯前端门禁（URL 参数 `?auth=1`），只能挡住直接双击 `main.html`，不是真正的权限校验；源码里可以看到密码
