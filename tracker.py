"""汇总 CSV 中各科目的学习时长。"""

import csv
from pathlib import Path


def summarize(path):
    totals = {}
    with path.open(encoding="utf-8-sig", newline="") as file:
        for row in csv.DictReader(file):
            subject = row["subject"].strip()
            minutes = int(row["minutes"])
            totals[subject] = totals.get(subject, 0) + minutes
    return totals


if __name__ == "__main__":
    totals = summarize(Path(__file__).with_name("study_log.csv"))
    for subject, minutes in sorted(totals.items()):
        print(f"{subject}：{minutes} 分钟")
    print(f"合计：{sum(totals.values())} 分钟")
