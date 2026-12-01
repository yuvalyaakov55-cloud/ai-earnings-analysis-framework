#!/usr/bin/env python3
"""Extract every NotebookLM prompt from the prompt files and fill in the company details.

Templates (placeholders kept):   python3 workflow/scripts/make_prompts.py
Filled for one company:          python3 workflow/scripts/make_prompts.py --company "Example Corp" --ticker EXMP \
                                    --quarter "Q3 2026" --anchor anchor.txt --out work/EXMP/prompts
"""
import argparse
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
ART = ROOT / "prompts" / "NotebookLM_Artifact_Prompts.md"
CONDENSED = ROOT / "prompts" / "NotebookLM_Condensed_Prompt.md"
MASTER = ROOT / "prompts" / "Earnings_Analysis_Prompt.md"

# output file name -> text that precedes its fenced block
BLOCKS = {
    "02_slide_deck.txt": "### Full prompt (slide_deck_prompt.txt)",
    "03_audio.txt": "### Full prompt (audio_prompt.txt)",
    "04_video.txt": "### Full prompt (video_prompt.txt)",
    "05_infographic.txt": "### Full prompt (infographic_prompt.txt)",
    "06_mind_map.txt": "### `--instructions` content",
    "07_data_table.txt": "### Primary prompt (data_table_prompt.txt)",
    "07a_table_valuation.txt": "### Variant A",
    "07b_table_buybacks.txt": "### Variant B",
    "07c_table_segments.txt": "### Variant C",
    "07d_table_track_record.txt": "### Variant D",
    "07e_table_contracts.txt": "### Variant E",
    "07f_table_catalysts.txt": "### Variant F",
}


def block_after(text, marker):
    """Return the first fenced block that follows a line starting with `marker`."""
    start = text.index("\n" + marker)
    lines = text[start + 1:].split("\n")
    out, inside = [], False
    for line in lines:
        if line.startswith("```"):
            if inside:
                return "\n".join(out).strip() + "\n"
            inside = True
            continue
        if inside:
            out.append(line)
    raise ValueError(f"no fenced block after {marker!r}")


def first_block(path):
    return re.search(r"^```[^\n]*\n(.*?)^```", path.read_text(encoding="utf-8"), re.S | re.M).group(1).strip() + "\n"


def collect():
    art = ART.read_text(encoding="utf-8")
    prompts = {"01_report.txt": first_block(CONDENSED), "00_master_analyst_prompt.txt": first_block(MASTER)}
    for name, marker in BLOCKS.items():
        prompts[name] = block_after(art, marker)
    return dict(sorted(prompts.items()))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--company"); p.add_argument("--ticker"); p.add_argument("--quarter")
    p.add_argument("--anchor", help="text file appended to every prompt (see prompts/anchor_template.txt)")
    p.add_argument("--out", default=str(ROOT / "prompts" / "notebooklm"))
    a = p.parse_args()
    if any([a.company, a.ticker, a.quarter]) and not all([a.company, a.ticker, a.quarter]):
        sys.exit("--company, --ticker and --quarter must be given together")
    out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)
    anchor = pathlib.Path(a.anchor).read_text(encoding="utf-8").strip() if a.anchor else ""
    for name, text in collect().items():
        if a.company:
            for ph, val in (("[Company Name]", a.company), ("[Company]", a.company), ("[Ticker]", a.ticker), ("[Q_ 20__]", a.quarter), ("[Q_20__]", a.quarter)):
                text = text.replace(ph, val)
        if anchor:
            if name == "01_report.txt":
                text = re.sub(r"^ANCHOR: \[.*\]$", lambda _: anchor, text, flags=re.M)
            elif name != "06_mind_map.txt":
                text = text.rstrip() + "\n\n" + anchor + "\n"
        (out / name).write_text(text, encoding="utf-8")
        print(f"{len(text):>7} chars  {out / name}")


if __name__ == "__main__":
    main()
