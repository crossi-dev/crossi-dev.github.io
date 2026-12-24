"""The counted figures. Source: the count of December 24, 2026 over the git history of Carlos's own repositories
(author date in Argentina, main branch, his commits only, no merges, bots or duplicates).

Mapp's repository of business documents is left out: it holds text, not code. Weeks run from Monday to Sunday.

Lines (app, testloc) come from the main repository of each project, without blanks, comments, generated files,
dependencies, data or documents.

calendar.csv has one row per day with commits and the project with the most commits that day.
load() stops the build if the calendar does not add up to the figures below.
"""
import csv, datetime as dt, pathlib

D = dt.date.fromisoformat
FACTS = dict(commits=8614, first=D("2026-03-04"), last=D("2026-12-22"), days=178, weekend=53, weeks=40, all_weeks=43, long_days=116,
    run=(20, D("2026-05-02"), D("2026-05-21")), proj=dict(
    velora=dict(commits=4132, days=88, prs=91, tests=423, app=173836, testloc=75663, first=D("2026-03-16"), last=D("2026-12-21")),
    mapp=dict(commits=3958, days=65, prs=161, tests=850, app=62046, testloc=227339, first=D("2026-09-15"), last=D("2026-12-21")),
    lectores=dict(commits=299, days=27, prs=26, tests=58, app=6648, testloc=6567, first=D("2026-07-22"), last=D("2026-12-22"))))

def monday(d): return d - dt.timedelta(d.weekday())
def longest(days):
    best, start = (0, None, None), days[0]
    for i, d in enumerate(days):
        if i and (d - days[i-1]).days > 1: start = d
        if (d - start).days + 1 > best[0]: best = ((d - start).days + 1, start, d)
    return best

def load():
    with open(pathlib.Path(__file__).parent / "data/calendar.csv", encoding="utf-8") as f:
        top = {D(r["date"]): r["project"] for r in csv.DictReader(f)}
    days = sorted(top)
    got = dict(first=days[0], last=days[-1], days=len(days), weekend=sum(d.weekday() > 4 for d in days),
        weeks=len({monday(d) for d in days}), all_weeks=(monday(days[-1]) - monday(days[0])).days // 7 + 1, run=longest(days))
    wrong = {k: (v, FACTS[k]) for k, v in got.items() if v != FACTS[k]}
    if wrong: raise SystemExit(f"calendar.csv does not match the counted figures: {wrong}")
    return dict(FACTS, top=top, present=set(top.values()), span=(FACTS["last"] - FACTS["first"]).days + 1)
