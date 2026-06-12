"""Generate platform-specific social media draft posts from a CSV queue."""

from __future__ import annotations

import argparse
import csv
import re
from dataclasses import dataclass
from datetime import date
from pathlib import Path


DISCLOSURE_DEFAULT = (
    "Disclosure: This post may contain affiliate links. I may earn a commission "
    "if you buy through my link, at no extra cost to you."
)

DISCLOSURE_SHORT = "Affiliate disclosure: I may earn from qualifying purchases."


@dataclass
class BrandProfile:
    name: str = "TBD"
    niche: str = "TBD"
    audience: str = "TBD"
    default_cta: str = "Learn more"


@dataclass
class ContentItem:
    index: int
    source_platform: str
    source_url: str
    content_pillar: str
    product_or_offer: str
    target_audience: str
    hook: str
    raw_caption: str
    cta: str
    affiliate_disclosure_required: bool
    status: str
    notes: str


def section_value(markdown: str, heading: str) -> str:
    pattern = rf"^## {re.escape(heading)}\s*$\n+(.*?)(?=\n## |\Z)"
    match = re.search(pattern, markdown, flags=re.MULTILINE | re.DOTALL)
    if not match:
        return "TBD"
    lines = [line.strip() for line in match.group(1).splitlines() if line.strip()]
    if not lines:
        return "TBD"
    value = lines[0]
    return value if value and value != "TBD" else "TBD"


def load_brand_profile(path: Path) -> BrandProfile:
    if not path.exists():
        return BrandProfile()

    markdown = path.read_text(encoding="utf-8")
    return BrandProfile(
        name=section_value(markdown, "Brand Name"),
        niche=section_value(markdown, "Niche"),
        audience=section_value(markdown, "Audience"),
        default_cta=section_value(markdown, "Default CTA"),
    )


def clean(value: str | None, fallback: str = "TBD") -> str:
    if value is None:
        return fallback
    value = value.strip()
    return value if value else fallback


def truthy(value: str) -> bool:
    return value.strip().lower() in {"1", "true", "yes", "y", "required"}


def slugify(value: str) -> str:
    value = value.lower().strip()
    value = re.sub(r"[^a-z0-9]+", "-", value)
    value = value.strip("-")
    return value[:60] or "social-post"


def load_queue(path: Path) -> list[ContentItem]:
    with path.open(newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        items = []
        for index, row in enumerate(reader, start=1):
            items.append(
                ContentItem(
                    index=index,
                    source_platform=clean(row.get("source_platform"), "TikTok"),
                    source_url=clean(row.get("source_url"), ""),
                    content_pillar=clean(row.get("content_pillar"), "Product awareness"),
                    product_or_offer=clean(row.get("product_or_offer"), "your offer"),
                    target_audience=clean(row.get("target_audience"), "your audience"),
                    hook=clean(row.get("hook"), "Here is something worth knowing"),
                    raw_caption=clean(row.get("raw_caption"), ""),
                    cta=clean(row.get("cta"), "Learn more"),
                    affiliate_disclosure_required=truthy(
                        row.get("affiliate_disclosure_required", "")
                    ),
                    status=clean(row.get("status"), "draft"),
                    notes=clean(row.get("notes"), ""),
                )
            )
    return items


def hashtags(item: ContentItem, brand: BrandProfile) -> str:
    candidates = [
        brand.niche,
        item.content_pillar,
        item.product_or_offer,
        "affiliate",
        "productreview",
        "tiktokfinds",
    ]
    tags = []
    for candidate in candidates:
        if not candidate or candidate == "TBD":
            continue
        tag = re.sub(r"[^A-Za-z0-9]", "", candidate.title())
        if tag and tag.lower() not in {existing.lower() for existing in tags}:
            tags.append(tag)
    return " ".join(f"#{tag}" for tag in tags[:8])


def disclosure(item: ContentItem, short: bool = False) -> str:
    if not item.affiliate_disclosure_required:
        return ""
    return DISCLOSURE_SHORT if short else DISCLOSURE_DEFAULT


def core_message(item: ContentItem) -> str:
    parts = [
        item.hook,
        f"For {item.target_audience}, this is about {item.product_or_offer}.",
    ]
    if item.raw_caption:
        parts.append(f"Source angle: {item.raw_caption}")
    return "\n".join(parts)


def instagram_caption(item: ContentItem, brand: BrandProfile) -> str:
    lines = [
        item.hook,
        "",
        f"If you are {item.target_audience}, this is worth a look:",
        f"{item.product_or_offer}.",
        "",
        item.cta or brand.default_cta,
    ]
    if item.affiliate_disclosure_required:
        lines.extend(["", disclosure(item, short=True)])
    lines.extend(["", hashtags(item, brand)])
    return "\n".join(line for line in lines if line is not None)


def facebook_caption(item: ContentItem, brand: BrandProfile) -> str:
    lines = [
        item.hook,
        "",
        f"I made this for {item.target_audience}.",
        f"The main idea: {item.product_or_offer}.",
    ]
    if item.raw_caption:
        lines.extend(["", f"Original note: {item.raw_caption}"])
    lines.extend(["", item.cta or brand.default_cta])
    if item.affiliate_disclosure_required:
        lines.extend(["", disclosure(item)])
    return "\n".join(lines)


def threads_post(item: ContentItem, brand: BrandProfile) -> str:
    cta = item.cta or brand.default_cta
    text = f"{item.hook}\n\n{item.product_or_offer} for {item.target_audience}.\n\n{cta}"
    if item.affiliate_disclosure_required:
        text = f"{text}\n\n{disclosure(item, short=True)}"
    return text


def optional_thread(item: ContentItem) -> list[str]:
    return [
        item.hook,
        f"The problem: {item.target_audience} need a clearer way to evaluate {item.product_or_offer}.",
        f"The angle: {item.content_pillar}.",
        f"Next step: {item.cta}",
    ]


def render_post(item: ContentItem, brand: BrandProfile) -> str:
    thread_lines = "\n".join(
        f"{number}. {text}" for number, text in enumerate(optional_thread(item), start=1)
    )

    return f"""# Generated Social Post

## Source

- Platform: {item.source_platform}
- URL: {item.source_url or "TBD"}
- Content pillar: {item.content_pillar}
- Product or offer: {item.product_or_offer}
- Target audience: {item.target_audience}
- Status: {item.status}
- Notes: {item.notes}

## Brand Context

- Brand: {brand.name}
- Niche: {brand.niche}
- Audience: {brand.audience}

## Core Message

{core_message(item)}

## Instagram

### Caption

{instagram_caption(item, brand)}

## Facebook Page

### Caption

{facebook_caption(item, brand)}

## Threads

### Single Post

{threads_post(item, brand)}

### Optional Thread

{thread_lines}

## Review Checklist

- [ ] Caption matches platform style
- [ ] Affiliate disclosure included if needed
- [ ] Product or offer is accurate
- [ ] CTA is clear
- [ ] No exaggerated or unsupported claims
- [ ] Ready to schedule
"""


def write_posts(items: list[ContentItem], brand: BrandProfile, output_dir: Path) -> list[Path]:
    output_dir.mkdir(parents=True, exist_ok=True)
    written = []
    today = date.today().isoformat()

    for item in items:
        slug_source = item.product_or_offer if item.product_or_offer != "your offer" else item.hook
        filename = f"{today}_{item.index:02d}_{slugify(slug_source)}.md"
        output_path = output_dir / filename
        output_path.write_text(render_post(item, brand), encoding="utf-8")
        written.append(output_path)

    return written


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate social media drafts from a TikTok-first content queue."
    )
    parser.add_argument(
        "--queue",
        default="templates/content_queue.csv",
        help="Path to the CSV content queue.",
    )
    parser.add_argument(
        "--brand",
        default="templates/brand_profile.md",
        help="Path to the Markdown brand profile.",
    )
    parser.add_argument(
        "--output",
        default="tmp/generated_posts",
        help="Directory where generated Markdown drafts should be written.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    queue_path = Path(args.queue)
    brand_path = Path(args.brand)
    output_dir = Path(args.output)

    if not queue_path.exists():
        print(f"Queue not found: {queue_path}")
        return 1

    items = load_queue(queue_path)
    if not items:
        print(f"No rows found in queue: {queue_path}")
        return 1

    brand = load_brand_profile(brand_path)
    written = write_posts(items, brand, output_dir)

    print(f"Generated {len(written)} draft post(s):")
    for path in written:
        print(f"- {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
