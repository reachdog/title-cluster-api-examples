"""Content kit: ad, blog and video ideas plus a brief and draft for one product.

Reads the title first, then writes the content from that saved result. The
output is a Markdown file. Check every claim before you publish.

    python groups/content_kit.py "Beeswax Taper Candles Set of 4 Natural"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reachdog import KEYWORD_TITLE, Run, arguments, save_sample

TOPICS = ["ad_topics", "blog_topics", "video_topics"]
WRITING = ["content_prompts", "keyword_content_groups", "buyer_journey_questions", "audience_fit",
           "content_brief", "content_drafts", "first_test"]


def to_markdown(title: str, topics: dict, writing: dict) -> str:
    lines = [f"# Content kit: {title}"]

    def section(heading: str, items: list) -> None:
        lines.extend(["", f"## {heading}", "", *items])

    for name, heading in (("ad_topics", "Ad ideas"), ("blog_topics", "Blog ideas"), ("video_topics", "Video ideas")):
        section(heading, [f"- **{t['title']}** ({t['channel']}): {t['angle']}" for t in topics[name] or []])
    section("Who it is for", [f"- **{a['audience']}**: {a['need']}" for a in writing["audience_fit"] or []])
    for brief in writing["content_brief"] or []:
        section("Brief", [f"Objective: {brief['objective']}", "", f"Audience: {brief['audience']}", "",
                          *[f"- {point}" for point in brief["key_points"]], "",
                          f"Facts to add: {', '.join(brief['missing_facts']) or 'none'}"])
    section("Questions to answer", [f"- {q['question']} ({q['stage']})"
                                    for group in writing["buyer_journey_questions"] or [] for q in group["items"]])
    section("Keyword themes", [f"- {g['title']}" for g in writing.get("keyword_content_groups") or []])
    section("Draft", [d["text"] for d in writing["content_drafts"] or []])
    section("Prompt for your AI model", [p["text"] for p in writing["content_prompts"] or []])
    section("First test", [f"{t['action']} {t['placement']} {t['observable_result']}"
                           for t in writing["first_test"] or []])
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = arguments(__doc__.splitlines()[0])
    parser.add_argument("title", nargs="?", default=KEYWORD_TITLE, help="product title")
    parser.add_argument("--out", type=Path, default=Path("content-kit.md"))
    args, run = parser.parse_args(), Run()
    found = run.title(args.title, ["product_type", "search_phrases"])
    source = run.result_id
    # Keyword themes need stored keywords, and some titles have none.
    wanted = [name for name in WRITING if found["search_phrases"] or name != "keyword_content_groups"]
    # Two requests, because one request allows 16 combinations of output and channel.
    topics = run.content(source, TOPICS, ["sem", "blog", "youtube"])
    writing = run.content(source, wanted, ["blog"])
    text = to_markdown(args.title, topics, writing)
    args.out.write_text(text, encoding="utf-8")
    print(text)
    print(f"Wrote {args.out}")
    if args.save_sample:
        save_sample("groups", Path(__file__).stem, run.calls, text)


if __name__ == "__main__":
    main()
