"""Compare matched PNG captures and write a binary change map. Requires Pillow."""

import argparse
import json
import math
from pathlib import Path

from PIL import Image, ImageChops


def load(path):
    with Image.open(path, formats=["PNG"]) as image:
        if getattr(image, "is_animated", False):
            raise ValueError("Expected a single frame per capture")
        return image.convert("RGBA")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    parser.add_argument("diff", type=Path, help="New PNG path, white where changed")
    parser.add_argument("--tolerance", type=int, default=0, help="Channel tolerance, 0 to 255")
    parser.add_argument("--max-percent", type=float, help="Exit 1 above this percentage")
    args = parser.parse_args()
    if not 0 <= args.tolerance <= 255:
        parser.error("--tolerance must be between 0 and 255")
    limit = args.max_percent
    if limit is not None and (not math.isfinite(limit) or not 0 <= limit <= 100):
        parser.error("--max-percent must be between 0 and 100")
    if args.diff.suffix.lower() != ".png":
        parser.error("Choose a new .png file for the diff")

    try:
        before, after = load(args.before), load(args.after)
        if before.size != after.size:
            raise ValueError(f"Capture sizes differ: {before.size} vs {after.size}")
        channels = ImageChops.difference(before, after).split()
        peak = channels[0]
        for channel in channels[1:]:
            peak = ImageChops.lighter(peak, channel)
        mask = peak.point([255 if i > args.tolerance else 0 for i in range(256)])
        with args.diff.open("xb") as output:
            mask.save(output, format="PNG")
    except (OSError, ValueError) as exc:
        parser.error(str(exc))

    count = mask.histogram()[255]
    percent = 100 * count / (mask.width * mask.height)
    print(json.dumps(dict(size=mask.size, changed_pixels=count, changed_percent=percent,
                          bbox_xyxy_exclusive=mask.getbbox(), tolerance=args.tolerance,
                          max_percent=limit, diff=str(args.diff))))
    return int(limit is not None and percent > limit)


if __name__ == "__main__":
    raise SystemExit(main())
