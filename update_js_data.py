"""一键更新本项目的两个运行时数据文件：

1. storage/wallpaper.js  —— 扫描 wallpapers/ 下的图片清单
2. storage/documents.js —— 扫描 documents/ 下的 Markdown，写入名称、修改时间、正文

用法：python3 update_js_data.py
说明：本地双击 file:// 无法让 JS 读文件夹，所以由本脚本预先生成 js。
"""

import json
from pathlib import Path

# 脚本所在目录，保证从任意位置运行都读写同一目录
BASE_DIR = Path(__file__).resolve().parent
WALLPAPER_DIR = BASE_DIR / "wallpapers"
DOCUMENTS_DIR = BASE_DIR / "documents"
STORAGE_DIR = BASE_DIR / "storage"
if not STORAGE_DIR.exists():
    STORAGE_DIR.mkdir(parents=True)

# 图片与文档的格式白名单，其它文件一律忽略
IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".gif", ".webp", ".bmp", ".avif"}
DOC_EXTS = {".md", ".markdown"}

# 排除非浏览内容的 md（如给 AI 看的项目提示文件）
DOC_EXCLUDE = {"prompt.md"}


def js_string(value):
    """把 Python 字符串转成合法的 JS 字符串字面量（含引号）。"""
    return json.dumps(value, ensure_ascii=False)


def update_wallpaper():
    """扫描 wallpapers/ 顶层图片，生成 wallpaper.js。"""
    if WALLPAPER_DIR.is_dir():
        images = sorted(
            (p for p in WALLPAPER_DIR.iterdir()
             if p.is_file() and p.suffix.lower() in IMAGE_EXTS),
            key=lambda p: p.name,
        )
        # 注意：清单路径必须和真实文件夹名一致（wallpapers，复数）
        paths = [f"wallpapers/{p.name}" for p in images]
    else:
        paths = []

    lines = [
        "// 自动生成，请勿手动编辑；增删图片后运行 update_js_data.py 更新",
        "window.NAV_WALLPAPERS = [",
    ]
    lines += [f"    {js_string(path)}," for path in paths]
    lines += ["];", ""]
    (STORAGE_DIR / "wallpaper.js").write_text("\n".join(lines), encoding="utf-8")
    return paths


def update_documents():
    """扫描 documents/ 下的 Markdown，生成 documents.js（按修改时间倒序）。"""
    docs = []
    if DOCUMENTS_DIR.is_dir():
        for p in DOCUMENTS_DIR.iterdir():
            if not p.is_file() or p.suffix.lower() not in DOC_EXTS:
                continue
            if p.name.lower() in DOC_EXCLUDE:
                continue
            docs.append({
                "name": p.stem,                       # 文档名 = 文件名（不含扩展名）
                "mtime": p.stat().st_mtime,           # 修改时间：页面据此排序
                "content": p.read_text(encoding="utf-8"),
            })

    # 越近修改的越靠前
    docs.sort(key=lambda d: d["mtime"], reverse=True)

    lines = [
        "// 自动生成，请勿手动编辑；增删或修改 md 后运行 update_js_data.py 更新",
        "window.NAV_DOCUMENTS = [",
    ]
    for doc in docs:
        lines.append("    {")
        lines.append(f'        "name": {js_string(doc["name"])},')
        lines.append(f'        "mtime": {doc["mtime"]:.3f},')
        lines.append(f'        "content": {js_string(doc["content"])}')
        lines.append("    },")
    lines += ["];", ""]
    (STORAGE_DIR / "documents.js").write_text("\n".join(lines), encoding="utf-8")
    return docs


def main():
    paths = update_wallpaper()
    docs = update_documents()

    print(f"已写入 wallpaper.js：{len(paths)} 张图片")
    for path in paths:
        print(f"  - {path}")
    print(f"已写入 documents.js：{len(docs)} 篇文档（按修改时间倒序）")
    for doc in docs:
        print(f"  - {doc['name']}")


if __name__ == "__main__":
    main()
