#!/usr/bin/env python3
"""Render a completed SKU job's distribution from validated local CSV results."""

import argparse
from collections import Counter
import csv
from datetime import datetime
import hashlib
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


def load_counts(job):
    summary = json.loads((job / "summary.json").read_text())
    if summary.get("status") != "complete":
        raise ValueError("Only completed job exports are supported")
    seen_skus, images, counts = set(), {}, Counter()
    with (job / "classification-results.csv").open(newline="") as stream:
        reader = csv.DictReader(stream)
        required = {"SkuId", "s3_uri", "label"}
        if not required.issubset(reader.fieldnames or []):
            raise ValueError("Results require SkuId, s3_uri and label columns")
        for row in reader:
            sku, uri, label = (row[key] for key in ("SkuId", "s3_uri", "label"))
            if not sku or not uri or not label or sku in seen_skus:
                raise ValueError("Empty result field or duplicate SKU")
            if uri in images and images[uri] != label:
                raise ValueError("Shared image has conflicting categories")
            seen_skus.add(sku)
            images[uri] = label
            counts[label] += 1
    if not counts:
        raise ValueError("No classified SKUs")
    if dict(counts) != summary["sku_category_counts"]:
        raise ValueError("CSV SKU counts differ from the completed summary")
    if dict(Counter(images.values())) != summary["image_category_counts"]:
        raise ValueError("CSV image counts differ from the completed summary")
    if len(seen_skus) != summary["skus_with_images"] or len(images) != summary["images"]:
        raise ValueError("CSV population totals differ from the completed summary")
    return summary, counts


def wrap_label(draw, text, font, width):
    lines, current = [], ""
    for word in text.split():
        candidate = f"{current} {word}".strip()
        if current and draw.textlength(candidate, font=font) > width:
            lines.append(current)
            current = word
        else:
            current = candidate
    return "\n".join([*lines, current])


def render_chart(summary, counts, title, destination):
    font_dir = Path("/usr/share/fonts/truetype/dejavu")
    regular = lambda size: ImageFont.truetype(str(font_dir / "DejaVuSans.ttf"), size)
    bold = lambda size: ImageFont.truetype(str(font_dir / "DejaVuSans-Bold.ttf"), size)
    label_font, small = regular(27), regular(23)
    width, height = 2600, 1640
    canvas = Image.new("RGB", (width, height), "#f7f9fc")
    draw = ImageDraw.Draw(canvas)
    total = sum(counts.values())
    left, right, top, bottom = 1160, 2260, 285, 1360
    draw.text((100, 65), title, font=bold(52), fill="#10233f")
    draw.text(
        (100, 144), "Product category distribution · Unique SKU count",
        font=regular(31), fill="#42516a",
    )
    draw.text(
        (100, 201),
        f"{total:,} mapped SKUs  |  {summary['images']:,} distinct images  |  "
        f"{summary['account']} / {summary['model']}",
        font=small, fill="#42516a",
    )
    ceiling = max(5000, ((max(counts.values()) + 4999) // 5000) * 5000)
    for tick in range(0, ceiling + 1, 5000):
        x = left + (right - left) * tick / ceiling
        draw.line((x, top, x, bottom), fill="#dce3ec", width=2)
        draw.text((x, bottom + 30), f"{tick:,}", font=small, fill="#59677c", anchor="mm")
    step = (bottom - top) / len(counts)
    palette = ("#245f9e", "#397bb5", "#4c90c2", "#64a4cb", "#78b6d2")
    for index, (label, count) in enumerate(counts.most_common()):
        y = top + step * (index + 0.5)
        text = wrap_label(draw, label, label_font, left - 145)
        draw.multiline_text(
            (left - 35, y), text, font=label_font, fill="#24334b",
            anchor="rm", align="right", spacing=6,
        )
        end = left + (right - left) * count / ceiling
        draw.rectangle(
            (left, y - 24, max(left + 3, end), y + 24),
            fill=palette[min(index, len(palette) - 1)],
        )
        pct = count / total * 100
        percentage = "<0.1%" if 0 < pct < 0.1 else f"{pct:.1f}%"
        draw.text(
            (end + 20, y), f"{count:,}  ({percentage})",
            font=bold(26), fill="#24334b", anchor="lm",
        )
    draw.text(
        ((left + right) / 2, bottom + 80), "Mapped unique SKUs",
        font=small, fill="#42516a", anchor="mm",
    )
    draw.line((100, 1480, width - 100, 1480), fill="#dce3ec", width=2)
    draw.text(
        (100, 1510), "Draft model classifications — human review pending",
        font=bold(24), fill="#6a4a16",
    )
    unmatched, missing = summary.get("unmatched_skus", 0), summary.get("missing_object_skus", 0)
    draw.text(
        (100, 1560),
        f"Not charted: {unmatched:,} unmatched SKUs + {missing:,} missing-object SKUs. "
        "Percentages use mapped SKUs, not all discovered SKUs.",
        font=small, fill="#59677c",
    )
    canvas.save(destination)


def build(job, title, output_name="category-distribution"):
    job = job.expanduser().resolve()
    if Path(output_name).name != output_name or output_name in {".", "..", ""}:
        raise ValueError("Output name must be a single filename stem")
    destinations = [job / f"{output_name}{suffix}" for suffix in (".png", ".csv", ".json")]
    if any(path.exists() for path in destinations):
        raise FileExistsError("Refusing to overwrite existing chart artifacts")
    summary, counts = load_counts(job)
    total = sum(counts.values())
    render_chart(summary, counts, title, destinations[0])
    with Image.open(destinations[0]) as image:
        image.verify()
    with destinations[1].open("x", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["category", "sku_count", "percent_of_mapped_skus"])
        for label, count in counts.most_common():
            writer.writerow([label, count, f"{100 * count / total:.6f}"])
    manifest = {
        "created_at": datetime.now().astimezone().isoformat(),
        "title": title, "model": summary["model"], "account": summary["account"],
        "mapped_skus": total, "distinct_images": summary["images"],
        "sku_category_counts": dict(counts),
        "unmatched_skus": summary.get("unmatched_skus", 0),
        "missing_object_skus": summary.get("missing_object_skus", 0),
        "validation": "CSV unique SKU and image counts match completed summary",
        "source_sha256": {
            name: hashlib.sha256((job / name).read_bytes()).hexdigest()
            for name in ("summary.json", "classification-results.csv")
        },
        "chart": str(destinations[0]), "counts_csv": str(destinations[1]),
        "model_calls": 0, "image_downloads": 0,
    }
    with destinations[2].open("x") as stream:
        stream.write(json.dumps(manifest, indent=2) + "\n")
    return manifest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--job-dir", type=Path, required=True)
    parser.add_argument("--title", required=True)
    parser.add_argument("--output-name", default="category-distribution")
    args = parser.parse_args()
    print(json.dumps(build(args.job_dir, args.title, args.output_name), indent=2))


if __name__ == "__main__":
    main()
