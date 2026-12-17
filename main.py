import os

ENTRY = """import { readdirSync, readFileSync, writeFileSync } from 'node:fs';
const file = readdirSync('/input').find(f => f.endsWith('.in'));
const lines = readFileSync('/input/' + file, 'utf8').split('\\n');
if (lines.at(-1) === '') lines.pop(); // final newline, not a row
if (lines.length > 1 && lines.at(-1) === '') lines.pop(); // trailing empty line
const unique = [...new Set(lines)]; // first occurrence wins, header first
writeFileSync('/output/' + file.slice(0, -3) + '.out',
  unique.length ? unique.join('\\n') + '\\n' : '');
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
