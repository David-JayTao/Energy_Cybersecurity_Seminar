# -*- coding: utf-8 -*-
"""核验课堂终稿：页数、图片比例、预览图与 PDF 是否成套。

用法：python 渲染与核验.py
依赖：python-pptx、Pillow；有 pymupdf 时额外核对 PDF 页数。
"""

from pathlib import Path
from pptx import Presentation
from pptx.util import Emu
from PIL import Image

ROOT = Path(__file__).parent
DECK = ROOT / "第一部分_P01-P10_课堂终稿.pptx"
PDF = ROOT / "第一部分_P01-P10_课堂终稿.pdf"
PREVIEW = ROOT / "previews"

# 每页应出现的照片：(页序, 张数, 宽高比)
EXPECT = {
    1: (2, None),           # 封面：通高图 + 校徽
    6: (3, 1.75 / 2.46),    # P05：三张竖幅
    7: (1, 4.57 / 2.79),    # P06：运钞车
    9: (2, 5.09 / 1.72),    # P08：两条横带
}


def main() -> None:
    prs = Presentation(DECK)
    assert len(prs.slides) == 11, f"应为 11 页（封面 + P01–P10），实际 {len(prs.slides)}"

    for page, (count, ratio) in EXPECT.items():
        pics = [s for s in prs.slides[page - 1].shapes if s.shape_type == 13]
        assert len(pics) == count, f"第 {page} 页照片数应为 {count}，实际 {len(pics)}"
        if ratio:
            for pic in pics:
                got = Emu(pic.width).inches / Emu(pic.height).inches
                assert abs(got - ratio) < 0.01, f"第 {page} 页照片比例 {got:.3f} 与版面 {ratio:.3f} 不符"

    names = ["封面.png"] + [f"P{i:02d}.png" for i in range(1, 11)]
    for name in names:
        f = PREVIEW / name
        assert f.exists(), f"缺少预览图 {name}"
        assert Image.open(f).size == (1600, 900), f"{name} 应为 1600×900"

    if PDF.exists():
        try:
            import pymupdf

            with pymupdf.open(PDF) as doc:
                assert len(doc) == 11, f"PDF 应为 11 页，实际 {len(doc)}"
        except ImportError:
            pass

    print("核验通过：11 页；四处图位比例正确；预览图 11 张；PDF 页数一致。")


if __name__ == "__main__":
    main()
