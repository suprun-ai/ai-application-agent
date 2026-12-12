# Setup guide

This guide sets up your own profile so the agent writes in your voice and only claims what's true about you. Sections 4 and 5 are coming soon.

## 1. What you need

- **Claude Code**, which runs the slash commands
- **Python 3** with the packages in requirements.txt: `pip install -r requirements.txt`
- **Microsoft Word on macOS**, which the PDF export uses. Without Word you can still build and check the .docx files, then export them yourself.
- About an hour to write your verified-facts file and voice guide. You only do this once.

## 2. Create your verified-facts file

This is the most important file. The agent may only claim what's written here, and the fact-checker blocks anything you mark as false.

1. Copy `examples/verified-facts.example.md` to `verified-facts.md`
2. Fill in the five sections:
   - **Verified facts:** every role, date, figure and qualification you can prove
   - **Exact wording rules:** the titles and phrasings that must be used exactly
   - **Never claim:** things that sound plausible but aren't true for you
   - **Disclose honestly:** gaps you'll admit to if a role asks
   - **Banned patterns:** lines the scanner blocks automatically (see below)
3. Read it line by line. When every line is true, add `**Status: APPROVED**` near the top. Until then, the checker reminds you that it's still a draft.

**Banned patterns.** Each line has the format `LEVEL | scope | regex | reason`:
- `LEVEL` is `FAIL` (blocks the export) or `WARN` (flags it for you to check)
- `scope` is `all`, `resume` or `letter`
- `regex` is the text to catch. Matching ignores case. `\b` marks a word boundary.
- `reason` is what the checker prints when the line matches

Example:

    FAIL | all | \b(supervisor|team leader)\b | Never held a supervising title

Whenever the AI slips in something false, add a pattern for it. That mistake can't get through again.

**Try it first:** run the checker on the sample letter, which has false claims planted in it:

    python3 scripts/claims_check.py cover-letter examples/cover-letter-draft.example.md --facts examples/verified-facts.example.md

You should see 3 FAIL and 1 WARN. Once your own file is ready, leave out `--facts` and it uses `verified-facts.md`.

## 3. Write your voice guide

The voice guide makes every cover letter sound like you rather than like an AI.

1. Copy `examples/voice-guide.example.md` to `voice-guide.md`
2. Fill in:
   - **Tone:** three or four lines on how you write
   - **Fixed opening paragraph:** the first paragraph of every letter, with only the role filled in
   - **Phrases you use** and **phrases you never use**
   - **Values you can speak to:** each one backed by a real example from your verified facts
3. After your first few letters, update it wherever a sentence didn't sound like you.

Tip: paste in two or three things you've written yourself (emails, old letters) and ask Claude to describe your tone. Then edit what it says.

## 4. Add your resume content to the template

Coming soon: the resume template and how to fill it in.

## 5. Run your first application

Coming soon: the commands that build, check and export an application.
