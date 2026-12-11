# what the job market says

data pulled 2026-12-11. this is a sample of four companies, not the market.

## bls

bls has no separate line for robotics engineers. the closest it publishes is electrical and electronics engineers: a median of $125,040 in may 2025, 297,900 jobs, and 8% projected growth from 2025 to 2035. electronics engineers except computer had a median of $130,220 (electrical engineers: $120,630). the typical entry requirement is a bachelor's degree, and bls says employers value internships and practical experience.

source: https://www.bls.gov/ooh/architecture-and-engineering/electrical-and-electronics-engineers.htm

o*net maps robotics engineers onto the bls category "engineers, all other", which had a 2025 median wage of $122,930 and 166,700 employed: https://www.onetonline.org/link/summary/17-2199.08

## real postings

base salary ranges that four companies published on their own job pages on 2026-12-11. base only, before equity.

| company | role | base range | link |
| --- | --- | --- | --- |
| figure | electrical engineer, torso | $120,000 to $250,000 | [posting](https://job-boards.greenhouse.io/figureai/jobs/4313470006) |
| figure | firmware engineering intern (winter 2027) | $40 to $45 an hour | [posting](https://job-boards.greenhouse.io/figureai/jobs/4601309006) |
| agility | senior electrical engineer | $174,000 to $226,000 | [posting](https://www.agilityrobotics.com/about/job-post?gh_jid=6103178004) |
| agility | staff firmware engineer | $205,000 to $265,000 | [posting](https://www.agilityrobotics.com/about/job-post?gh_jid=5789714004) |
| apptronik | senior embedded linux engineer | $210,000 to $235,000 | [posting](https://boards.greenhouse.io/apptronik/jobs/6216214004?gh_jid=6216214004) |
| 1x | mechanical engineer | $145,250 to $175,950 | [posting](https://jobs.ashbyhq.com/1x/3398e992-b02a-4d39-aabe-f4ac2bb6591d) |
| 1x | senior motor control engineer | $180,000 to $230,000 | [posting](https://jobs.ashbyhq.com/1x/7e9120d6-87d0-458b-b0ec-3b6ea5ea9dc7) |
| figure | helix ai engineer, video pretraining | $200,000 to $400,000 | [posting](https://job-boards.greenhouse.io/figureai/jobs/4671703006) |
| 1x | ai researcher | $250,000 to $350,000 | [posting](https://jobs.ashbyhq.com/1x/2d0f6eec-6e64-403f-baf7-330fe81b1473) |

ai roles reach the highest ceilings. hardware roles are not cheap either, and in this sample there are more of them. most of these are mid to senior roles and only one is an internship. bls says a bachelor's degree is the typical way in, so read the numbers as where you are heading, not where you start.

## the title count

| | hardware titles | ai titles |
| --- | --- | --- |
| engineering titles that name it | 65 | 26 |
| of those, postings that mention a phd anywhere in the text | 10 of 65 | 14 of 26 |

a phd mention is not a requirement. most are "or", "preferred" or "plus".

method: i pulled the public job boards on 2026-12-11 (greenhouse for figure, agility and apptronik, ashby for 1x): 376 postings in total.

- figure: 111 postings, https://job-boards.greenhouse.io/figureai
- agility: 60 postings, https://www.agilityrobotics.com/careers
- apptronik: 77 postings, https://apptronik.com/careers/job-listings
- 1x: 128 postings, https://jobs.ashbyhq.com/1x

a posting counts as hardware if its title has an engineer, researcher, scientist or architect word and one of: mechanical, electrical, firmware, embedded, pcb, actuat (so actuator and actuation), harness, hardware, power electronics, motor, drivetrain, thermal, emi. it counts as ai if the title has ai, ml, machine learning, learning, research, reinforcement, helix or data scientist (ai is checked first). titles with any of these words are excluded first: recruiter, buyer, manager, director, security, supplier, supply, quality, facilities, network, devops, build engineer, erp, detection. the exact patterns are in [count_titles.py](count_titles.py). that leaves 285 of the 376 postings uncounted: operations, manufacturing, supply chain, finance, people and security roles, plus software, controls and systems titles with no hardware or ai keyword. it is a title count, not a hiring forecast, and four companies are a sample, not the market.

reproduce it: [postings.csv](postings.csv) has every title with its category, and `python3 count_titles.py` re-counts from the titles. the phd column was computed from the full posting text on the day, which this repo does not store.
