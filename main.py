#!/usr/bin/env python3
"""
multiply_overlay.py
Apply a multiplicative blend of a mask image onto a main image
with the mask’s top-left corner placed at (500, 500).

Usage:
    python multiply_overlay.py main.jpg mask.png output.jpg
"""

import sys
from PIL import Image

def multiply_blend(main_path, mask_path, out_path, padding=24):
    # --- 1. Load images ------------------------------------------------------
    main = Image.open(main_path).convert("RGBA")   # ensure alpha support
    mask = Image.open(mask_path).convert("RGBA")

    mask = mask.resize((64, 64), Image.LANCZOS)

    # --- 3. Compute bottom-right offset with 50 px padding -------------------
    mw, mh = mask.size
    ow, oh = main.size
    offset = (ow - mw - padding, oh - mh - padding)


    canvas = Image.new("RGBA", main.size, (0, 0, 0, 0))
    # --- 3. Paste the mask onto the canvas at the requested offset ----------
    # (Anything outside the canvas is clipped automatically.)
    canvas.paste(mask, offset)

    # --- 4. Multiply-blend the canvas onto the main image --------------------
    result = Image.composite(
        Image.alpha_composite(main, canvas),   # multiply needs RGBA
        main,
        canvas.split()[-1]                     # use alpha as mask
    )
    # Pillow’s blend modes are limited; true multiply is done like this:
    result = Image.blend(main, result, 1.0)    # 1.0 = full strength

    # --- 5. Save -------------------------------------------------------------
    result.convert("RGB").save(out_path, quality=95)
    print(f"Saved result to {out_path}")

if __name__ == "__main__":
    if len(sys.argv) != 4:
        print("Usage: python multiply_overlay.py main.jpg mask.png output.jpg")
        sys.exit(1)
    multiply_blend(sys.argv[1], sys.argv[2], sys.argv[3])