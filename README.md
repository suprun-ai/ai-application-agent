# ai-application-agent

An AI agent that researches a company, tailors your resume and cover letter to the job, then fact-checks every claim against your own verified facts before anything is exported.

Built with Claude Code (custom slash commands) and Python.

## Why I built it

I've sent 340+ job applications. Using AI to tailor each one saved hours, but it kept slipping in things I never said: a job title I didn't hold, percentages I never achieved, wrong dates. One wrong claim in an application can cost you the job, or come up in an interview where you can't defend it.

So I built a pipeline where the AI does the writing, but a separate check decides what's allowed to go out.

One other thing is also worth noting, and that is, that the resume and cover letters are built on a strict templated model that I created after attending employability events, speaking with my mentor, and putting myself in the perspective of a hiring manager, which I find to be the most important part of this skill that is actually going to increase users' ability to land interviews, at least I'm convinced it will (unless of course too many people start using it and it becomes obsolete). 

## How it works

1. Research the company
- Reads primary sources (annual reports, newsrooms, stock exchange announcements), not search summaries
- Pulls the company's stated values, where it's investing, and one recent real deal or project with a concrete detail
- Saves a reusable company card with a source URL and date for every fact, so any line in the letter can be traced and defended in an interview

2. Build the resume and cover letter
- Starts from a proven resume and cover letter structure (included), filled with your own content: the layout, fonts and section order never change
- Tailors only what you mark as tailorable, such as the summary line, bullet wording and order, and skills emphasis
- Supports multiple resume variants (e.g. sales vs analytical) and picks one based on the role
- Writes the cover letter in your voice, using a voice guide you write once
- Every letter names one recent real deal or project from the research, says why it matters to you, and links one of the company's stated values to something you've actually done
- For finance roles (investment banking, corporate finance, private equity, property, valuation), it can break down one recent deal in figures: price or size, implied multiple or premium, funding, and one observation, with every calculation written out and sourced
- One command builds both documents and exports them to PDF

3. Fact-check before export
- Checks every claim against a verified-facts file that you write and approve
- A pattern scanner blocks claims you've marked as false (wrong titles, made-up figures, wrong dates). Add a new pattern whenever you catch a mistake, and it never comes back
- An optional independent checker (a second AI agent) reviews the documents cold, without seeing the writer's reasoning (though I will say it easily eats up a lot of credits so best for max and ultra users)
- A QA check catches formatting problems, leftover placeholders and bullets with no numbers

## Your profile: what you set up once

| File | What goes in it |
|---|---|
| verified-facts | Your real roles, dates, figures and exact wording, plus a list of claims you can't make |
| voice-guide | How you write: tone, phrases you use, phrases you never use, your opening paragraph |
| Resume content | Your roles and bullets, slotted into the included template |
| Cover letter base | The letter layout the agent fills in |

The examples/ folder has a complete profile for a made-up person, so you can see the format before writing your own.

## Results

- Run on an old AI-drafted resume of mine, the fact-check caught 8 false claims
- All 20 applications I built on the first day of using the pipeline passed it clean

## Tech

Claude Code · Python · python-docx · lxml · Microsoft Word (PDF export)

## Status

In progress: I'm building the generalised version and a setup guide from my personal pipeline. Star the repo to follow along.

## Author

suprun-ai · Bachelor of Commerce · building in public as part of a 2027 AI curriculum
