"""Report the saved slide order and title hints without changing a PPTX."""

import argparse
import json
import posixpath
import xml.etree.ElementTree as ET
import zipfile


NS = {
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    "rel": "http://schemas.openxmlformats.org/package/2006/relationships",
    "p14": "http://schemas.microsoft.com/office/powerpoint/2010/main",
}


def title_hint(slide):
    fallback = None
    for shape in slide.findall("p:cSld/p:spTree//p:sp", NS):
        placeholder = shape.find("p:nvSpPr/p:nvPr/p:ph", NS)
        kind = placeholder.get("type") if placeholder is not None else None
        if kind in {"dt", "sldNum", "ftr", "hdr"}:
            continue
        lines = []
        for paragraph in shape.findall("p:txBody/a:p", NS):
            text = "".join(node.text or "" for node in paragraph.findall(".//a:t", NS))
            if text.strip():
                lines.append(" ".join(text.split()))
        if kind in {"title", "ctrTitle"} and lines:
            return " ".join(lines)[:180], "title-placeholder"
        if lines and fallback is None:
            fallback = lines[0][:180]
    return (fallback, "first-text") if fallback else (None, None)


def inventory(path):
    with zipfile.ZipFile(path) as package:
        presentation = ET.fromstring(package.read("ppt/presentation.xml"))
        relationships = ET.fromstring(
            package.read("ppt/_rels/presentation.xml.rels")
        )
        parts = {
            rel.attrib["Id"]: rel.attrib["Target"]
            for rel in relationships.findall("rel:Relationship", NS)
            if rel.attrib.get("Type", "").endswith("/slide")
            and rel.get("TargetMode") != "External"
        }
        sections = {
            slide_id.attrib["id"]: section.get("name")
            for section in presentation.findall(".//p14:sectionLst/p14:section", NS)
            for slide_id in section.findall("p14:sldIdLst/p14:sldId", NS)
        }
        slides = []
        for number, ref in enumerate(
            presentation.findall("p:sldIdLst/p:sldId", NS), start=1
        ):
            slide_id = ref.attrib["id"]
            target = parts[ref.attrib[f"{{{NS['r']}}}id"]]
            part = (
                target.lstrip("/")
                if target.startswith("/")
                else posixpath.normpath(posixpath.join("ppt", target))
            )
            slide = ET.fromstring(package.read(part))
            title, title_source = title_hint(slide)
            slides.append(
                {
                    "slide": number,
                    "slide_id": slide_id,
                    "part": part,
                    "hidden": slide.get("show") in {"0", "false"},
                    "section": sections.get(slide_id),
                    "title_hint": title,
                    "title_source": title_source,
                }
            )
        return slides


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pptx", help="Path to a local PowerPoint copy")
    args = parser.parse_args()
    try:
        slides = inventory(args.pptx)
    except (OSError, ET.ParseError, KeyError, zipfile.BadZipFile) as error:
        parser.exit(1, f"Could not inventory {args.pptx}: {error}\n")
    print(json.dumps(slides, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
