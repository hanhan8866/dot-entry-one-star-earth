"""Entry program for make.fun: writes the two-sentence alien review to /output/entry.txt.
Deterministic, stdlib only, no network, no clock, no files outside the repo.
The text is two sentences and 188 characters, inside the 1-250 character gate.
"""
import os

LINE = 'The brochure promised a blue paradise, but the locals charge rent to sleep indoors and the weather changes its mind every hour. One star — the gravity works, the customer service does not.'

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
