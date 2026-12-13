#!/usr/bin/env python3
"""按仓库当前内容重建 v9.3 CyIME 专用发布包（jde-9.3.zip）。

与通用包内容相同（分词键 / English 自动切分 / 中英混输等全部特性），
额外加入 CyIME 专属字体配置与说明，顶层目录为 jde-9.3：
  - xime.custom.yaml              （防方框字体配置，装好即生效）
  - fonts/xime.custom.snippet.yaml（合并用片段）
  - README_CyIME.md               （替换通用 README）

输出：jde-9.3.zip → jde-9.3/
"""
import os
import sys
import zipfile

REPO = "/workspace/rime-JDhe-mobile"
# 复用通用包的 FILES 列表，保证新特性同步
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_release_zip import FILES  # noqa: E402

# zip 内路径 → 仓库内源路径（用 CyIME 说明替换通用 README）
CYIME_OVERRIDES = {
    "README.md": "cyime/README_CyIME.md",   # dst README.md ← 源 cyime/README_CyIME.md
}
CYIME_EXTRA = [
    "xime.custom.yaml",
    "fonts/xime.custom.snippet.yaml",
    "README_CyIME.md",
]
TOP = "jde-9.3"
NAME = "jde-9.3.zip"


def main():
    outdir = sys.argv[1] if len(sys.argv) > 1 else "/workspace"
    # 校验所有源文件存在
    srcs = []
    for rel in FILES:
        # (源路径, zip内目标路径)
        srcs.append((CYIME_OVERRIDES.get(rel, rel), rel))
    for rel in CYIME_EXTRA:
        srcs.append((os.path.join("cyime", rel), rel))
    missing = [s for s, _ in srcs if not os.path.isfile(os.path.join(REPO, s))]
    if missing:
        raise SystemExit("仓库缺少文件: " + str(missing))

    path = os.path.join(outdir, NAME)
    if os.path.exists(path):
        os.remove(path)
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for src, dst in srcs:
            z.write(os.path.join(REPO, src), TOP + "/" + dst)
    print(f"{NAME}: {os.path.getsize(path)} bytes, {len(srcs)} 条目")

    with zipfile.ZipFile(path) as z:
        for rel in ("xime.custom.yaml", "README_CyIME.md",
                    "lua/english_split.lua", "melt_eng.dict.yaml"):
            assert z.read(TOP + "/" + rel), rel
        print("校验通过：CyIME 字体配置 + 新特性文件齐全")


if __name__ == "__main__":
    main()
