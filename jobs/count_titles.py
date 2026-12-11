"""count hardware and ai engineering titles in postings.csv.

usage: python3 count_titles.py

the title rules are the ones described in README.md, and the patterns below are the exact ones. it prints the counts per
category, so you can check the numbers or change the rules and see what moves.
"""
import csv, re, collections

HWK = r'mechanical|electrical|firmware|embedded|pcb|actuat|harness|hardware|power electronics|motor|drivetrain|thermal|emi'
AIK = r'\bai\b|\bml\b|machine learning|robot learning|learning|research|reinforcement|helix|data scientist'
EXC = r'recruiter|buyer|manager|director|security|supplier|supply|quality|facilities|network|devops|build engineer|erp|detection'

def category(title):
    t = title.lower()
    if not any(w in t for w in ('engineer', 'researcher', 'scientist', 'architect')):
        return 'not counted'
    if re.search(EXC, t):
        return 'not counted'
    if re.search(AIK, t):
        return 'ai'
    if re.search(HWK, t):
        return 'hardware'
    return 'not counted'

rows = list(csv.DictReader(open('postings.csv', newline='')))
counts = collections.Counter(category(r['title']) for r in rows)
print('postings:', len(rows))
for k in ('hardware', 'ai', 'not counted'):
    print(k + ':', counts[k])
