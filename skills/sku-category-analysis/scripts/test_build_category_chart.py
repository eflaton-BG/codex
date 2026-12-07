import csv
import json

from PIL import Image
import pytest

import build_category_chart as chart


@pytest.fixture
def job(tmp_path):
    summary = {
        "status": "complete", "images": 2, "skus_with_images": 3,
        "sku_category_counts": {"Bagged": 2, "Apparel": 1},
        "image_category_counts": {"Bagged": 1, "Apparel": 1},
        "account": "Fixture", "model": "fixture-model",
        "unmatched_skus": 1, "missing_object_skus": 1,
    }
    (tmp_path / "summary.json").write_text(json.dumps(summary))
    with (tmp_path / "classification-results.csv").open("w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["SkuId", "s3_uri", "label"])
        writer.writerows([
            ["sku1", "s3://bucket/shared.png", "Bagged"],
            ["sku2", "s3://bucket/shared.png", "Bagged"],
            ["sku3", "s3://bucket/other.png", "Apparel"],
        ])
    return tmp_path


def test_shared_image_preserves_sku_denominator_and_chart_artifacts(job):
    result = chart.build(job, "Fixture")
    assert result["mapped_skus"] == 3
    assert result["distinct_images"] == 2
    assert result["model_calls"] == result["image_downloads"] == 0
    with Image.open(result["chart"]) as image:
        assert image.size == (2600, 1640)
        image.verify()
    with (job / "category-distribution.csv").open() as stream:
        rows = list(csv.DictReader(stream))
    assert [row["sku_count"] for row in rows] == ["2", "1"]
    assert float(rows[0]["percent_of_mapped_skus"]) == pytest.approx(200 / 3)
    original = (job / "category-distribution.png").read_bytes()
    with pytest.raises(FileExistsError):
        chart.build(job, "Do not overwrite")
    assert (job / "category-distribution.png").read_bytes() == original


@pytest.mark.parametrize("mutate", ["incomplete", "totals", "sku_counts", "image_counts"])
def test_summary_must_agree_with_actual_results(job, mutate):
    path = job / "summary.json"
    summary = json.loads(path.read_text())
    if mutate == "incomplete":
        summary["status"] = "running"
    elif mutate == "totals":
        summary["skus_with_images"] += 1
    elif mutate == "sku_counts":
        summary["sku_category_counts"]["Bagged"] += 1
    else:
        summary["image_category_counts"]["Bagged"] += 1
    path.write_text(json.dumps(summary))
    with pytest.raises(ValueError):
        chart.build(job, "Invalid")
    assert not (job / "category-distribution.png").exists()


@pytest.mark.parametrize("row", [
    ["sku1", "s3://bucket/new.png", "Bagged"],
    ["sku4", "s3://bucket/shared.png", "Apparel"],
    ["", "s3://bucket/new.png", "Bagged"],
])
def test_duplicate_sku_conflicting_image_and_empty_fields_are_refused(job, row):
    with (job / "classification-results.csv").open("a", newline="") as stream:
        csv.writer(stream).writerow(row)
    with pytest.raises(ValueError):
        chart.load_counts(job)


def test_output_cannot_escape_job(job):
    with pytest.raises(ValueError):
        chart.build(job, "Invalid", "../elsewhere")
