#!/usr/bin/env python3
"""Extract hear-sample + get-started-form CSS for Home v3 reuse."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def extract_prefixed_rules(css: str, prefixes: tuple[str, ...]) -> str:
    """Keep only top-level rule blocks whose selector mentions any prefix."""
    out = []
    i = 0
    n = len(css)
    while i < n:
        # skip whitespace / comments between rules
        while i < n and css[i].isspace():
            i += 1
        if i >= n:
            break
        if css.startswith("/*", i):
            end = css.find("*/", i + 2)
            i = n if end < 0 else end + 2
            continue
        # media query or rule
        brace = css.find("{", i)
        if brace < 0:
            break
        header = css[i:brace].strip()
        # find matching closing brace
        depth = 0
        j = brace
        while j < n:
            if css[j] == "{":
                depth += 1
            elif css[j] == "}":
                depth -= 1
                if depth == 0:
                    j += 1
                    break
            j += 1
        block = css[i:j]
        if header.startswith("@media"):
            # keep only matching nested content
            inner = css[brace + 1 : j - 1]
            kept = extract_prefixed_rules(inner, prefixes)
            if kept.strip():
                out.append(f"{header} {{\n{kept}\n}}\n")
        elif any(p in header for p in prefixes):
            out.append(block.strip() + "\n")
        i = j
    return "\n".join(out)


def main():
    prefixes = ("hear-sample", "get-started-form")
    chunks = []
    for name in ("layout.css", "responsive.css"):
        css = (ROOT / "css" / name).read_text(encoding="utf-8")
        extracted = extract_prefixed_rules(css, prefixes)
        chunks.append(f"/* from {name} */\n{extracted}")
    # Minimal variables used by these blocks (fallbacks if variables.css not fully needed)
    preamble = """/* Home v3: legacy Hear-a-sample card + Get Started form blocks */
.hv3 {
  --section-padding-y: 96px;
  --section-padding-x: 64px;
  --page-padding: 64px;
  --space-xs: 4px;
  --space-sm: 8px;
  --space-md: 16px;
  --space-lg: 24px;
  --space-xl: 32px;
  --space-2xl: 48px;
  --space-3xl: 64px;
  --color-white: #fff;
  --color-black: #000;
  --color-primary: #0f5ad7;
  --color-dark: #040a1a;
  --color-gray: #4b5468;
  --color-light-gray: #848a99;
  --color-border: #dee5ee;
  --color-very-dark-bg: #040a1a;
  --font-primary: 'Inter', system-ui, -apple-system, 'Segoe UI', sans-serif;
  --font-secondary: 'Lexend Deca', 'Inter', system-ui, sans-serif;
  --radius-md: 12px;
  --radius-lg: 16px;
  --radius-xl: 24px;
  --radius-full: 999px;
}
@media (max-width: 768px) {
  .hv3 {
    --section-padding-y: 64px;
    --section-padding-x: 16px;
    --page-padding: 16px;
  }
}

"""
    out = ROOT / "css" / "home-v3-legacy-blocks.css"
    out.write_text(preamble + "\n".join(chunks), encoding="utf-8")
    print(f"wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
