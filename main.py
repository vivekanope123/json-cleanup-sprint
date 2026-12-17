import os
from os import environ
from os.path import join

PROGRAM = """// JSON cleanup: first record per id wins, sorted by numeric id.
// Standard library only; stdin in, only the result on stdout.
let input = "";
process.stdin.setEncoding("utf8");
process.stdin.on("data", (chunk) => { input += chunk; });
process.stdin.on("end", () => {
  // An empty array (or empty input) simply yields an empty array.
  const records = input.trim() === "" ? [] : JSON.parse(input);

  // One pass: a Map keyed by id keeps the first record seen for each id,
  // whole and untouched, so every field (nested ones too) is preserved.
  const firstById = new Map();
  for (const record of records) {
    if (!firstById.has(record.id)) firstById.set(record.id, record);
  }

  // Numeric order, negatives included. Comparing with < and > instead of
  // subtracting keeps the order exact for large safe-integer ids.
  const cleaned = [...firstById.values()].sort((a, b) =>
    a.id < b.id ? -1 : a.id > b.id ? 1 : 0);

  process.stdout.write(JSON.stringify(cleaned) + "\\n");
});
"""


def main():
    out_dir = environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(join(out_dir, "entry.txt"), "w") as fh:
        fh.write(PROGRAM)


if __name__ == "__main__":
    main()
