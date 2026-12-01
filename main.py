#!/usr/bin/env python3
"""Donut Duel: a 1 kg high-protein donut recipe, validated before writing."""
import os
import re
import sys

ENTRY = """Pillowy Vanilla Protein Donuts (1 kg flour, about 24 donuts)
Mix: 1,000 g high-protein flour (13-14% protein), 14 g instant yeast, 120 g sugar, 12 g salt, 4 eggs (200 g), 420 g warm milk (35°C), 90 g soft butter, 5 g vanilla.
Knead 10-12 min until smooth, stretchy and glossy; rest 10 min, knead 2 min more for an airy crumb.
Proof covered 60-75 min at 26-28°C until doubled; roll 12 mm thick, cut 8 cm rings, proof 30-40 min until puffy.
Fry at 175-180°C, 60-75 sec per side until deep golden; drain on a rack 2 min so they stay light, not greasy.
Glaze A: 200 g icing sugar + 35 g milk + vanilla. Glaze B: 150 g icing sugar + 25 g cocoa + 40 g milk + a pinch of salt.
Tips: 1) Fry one test donut first: pale means oil too cool, dark too fast means too hot. 2) Never crowd the pot; a temperature drop makes greasy donuts. 3) Glaze while warm, store airtight, reheat 5 seconds to bring back the softness."""
MAX_CHARS = 1000
MIN_CHARS = 400
ENCODING = "utf-8"
OUTPUT_NAME = "entry.txt"
EXPECTED_GLAZES = 2
REQUIRED = ("1,000 g", "yeast", "sugar", "eggs", "milk", "butter", "salt")
STEPS = ("Knead", "Proof", "Fry")
GLAZE_NAMES = ("Glaze A", "Glaze B")
TIP_MARKS = ("1)", "2)", "3)")
FRY_TEMP = re.compile(r"Fry at (\d+)-(\d+)°C")

def fail(message):
    """Print the rejection reason to stderr and exit with status 1."""
    print(f"rejected: {message}", file=sys.stderr)
    raise SystemExit(1)

def check_length(text):
    """The recipe must be substantial yet stay inside the character gate."""
    if not text.strip():
        fail("entry is empty")
    if len(text) > MAX_CHARS:
        fail(f"entry is {len(text)} characters, over the {MAX_CHARS} limit")
    if len(text) < MIN_CHARS:
        fail(f"entry is {len(text)} characters, too thin for a full recipe")

def check_glazes(text):
    """Exactly two named glaze variations must be offered."""
    found = sum(text.count(name) for name in GLAZE_NAMES)
    if found != EXPECTED_GLAZES:
        fail(f"entry names {found} glazes, expected {EXPECTED_GLAZES}")

def check_fry_temperature(text):
    """The frying step must carry a sane, ordered temperature range."""
    match = FRY_TEMP.search(text)
    if match is None:
        fail("entry is missing the frying temperature range")
    low, high = int(match.group(1)), int(match.group(2))
    if not 160 <= low < high <= 190:
        fail(f"frying range {low}-{high}°C is outside the safe donut band")

def check_entry(text):
    """Reject the recipe unless every required element is present."""
    check_length(text)
    for word in REQUIRED + STEPS:
        if word not in text:
            fail(f"entry is missing {word!r}")
    check_glazes(text)
    check_fry_temperature(text)
    for mark in TIP_MARKS:
        if mark not in text:
            fail(f"entry is missing tip {mark}")

def write_output():
    """Validate the recipe, write it, then read it back byte for byte."""
    check_entry(ENTRY)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, OUTPUT_NAME)
    with open(path, "w", encoding=ENCODING) as handle:
        handle.write(ENTRY + "\n")
    with open(path, "rb") as handle:
        if handle.read() != (ENTRY + "\n").encode(ENCODING):
            fail("output_mismatch: written bytes differ from entry")

def main():
    """Entry point: validate, write, verify."""
    write_output()

if __name__ == "__main__":
    main()
