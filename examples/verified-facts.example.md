# Verified facts: Jane Doe (example profile)

Everything the agent may claim must trace back to this file. Edit it for yourself, then approve it line by line.

## 1. Verified facts

- Bachelor of Business, Example University, 2021-2024
- Retail Sales Associate, Northside Books, Mar 2022 - Dec 2024 (part-time)
  - Served about 60 customers per shift
  - Ran the weekly stock count for the fiction section
- Marketing Intern, Bright Co, Jan 2024 - Feb 2024 (6 weeks)
  - Wrote 12 social posts; the best one reached 4,000 views
- Skills: Excel (pivot tables, VLOOKUP), Canva, basic SQL

## 2. Exact wording rules

- Job title is "Retail Sales Associate", never "Supervisor" or "Team Leader"
- Internship length is "6 weeks", never "3 months"
- Write "Bachelor of Business" only, without naming a major

## 3. Never claim

- Managing or training staff
- Any sales figure or percentage growth (none was recorded)
- Fluency in any language other than English

## 4. Disclose honestly

- Has no current driver's licence; will say so if a role requires one

## 5. Banned patterns

The scanner blocks any line matching these. Format: LEVEL | scope | regex | reason

```claims-patterns
FAIL | all | \b(supervisor|team leader)\b | Jane never held a supervising title
FAIL | all | \b3 months\b.{0,30}\bintern | The internship was 6 weeks
FAIL | all | \bincreased sales\b | No sales figures were recorded
WARN | all | \bfluent\b | Only English is verified
```
