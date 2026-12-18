# Automations (n8n ↔ Bullhorn ↔ Webflow)

n8n: aniekvelthuizen.app.n8n.cloud, personal project of Aniek. Sub-flow for the login: `Bullhorn Auth` (`yQ8kbTUkXQCD0UKL`). Vacancies to the site: `Vacature-sync Bullhorn → Webflow` (`5DD22eYQBW6dlE6o`), weekdays 8, 12 and 16.

## 2026-12-18 — Applications to Bullhorn (Aniek Velthuizen, via Claude)
Flow `Sollicitaties Webflow → Bullhorn` (`ozahmzuiQipIzNYw`), published. Source: the form **Opportunity Application** (`6aecb82b39b1ab79f53cde53`) and, since later that day, **Form Section Resume** (see below). The Contact form is not sent to Bullhorn.
- **When:** at once on a submission (Webflow webhook), plus a safety net every day at 8:20, 12:20 and 16:20 for what was missed or failed. The safety net skips submissions younger than 10 minutes, so the two routes never handle the same one at the same time. Chosen over only 3× a day: a recruiter sees an applicant immediately.
- **Link to the vacancy:** hidden field **Bullhorn ID** in the apply form (prop Bullhorn ID on Opportunity Detail, group Apply, bound to the CMS field `bullhorn-id`). Not by title: titles can repeat.
- **In Bullhorn:** candidate found by email or created (status Active, source Website, comment with the vacancy title); an existing candidate's data is never overwritten. Job submission with status New Lead, source Company Website, web response date; not made twice for the same candidate and vacancy. CV as a file of type Resume.
- **No Bullhorn ID** (internal vacancy): candidate and CV only, no job submission.
- **Failure:** the other applications continue, the run ends red, the next safety net tries again.
- **Privacy:** data table `HumAIn verwerkte sollicitaties` keeps ids only; successful runs are not stored in n8n, failed ones are.
- **Tested** with a fake person (candidate 45, job submission 1 on test vacancy 6, file 12 in Bullhorn): new, repeated, existing candidate, unknown vacancy, no Bullhorn ID. **Not yet tested:** a real submission from the site (Turnstile), so the form of Webflow's CV link is unconfirmed.
- If the form is ever rebuilt, its id changes: update it in `Formulieren` and `Alleen sollicitatie en resume`.

## 2026-12-18 — Submit Resume to Bullhorn too (owner: Aniek Velthuizen, via Claude)
Same flow, no second one: **Form Section Resume** has two ids in Webflow, `6aec91b50b013cb9e3e7d458` (/submit-resume) and `6aec91b50b013cb9e3e7d455` (/contact); both are included.
- **In Bullhorn:** candidate and CV, no job submission.
- **Discipline, availability, notes:** in the comment of a new candidate and in the description of the CV file. An existing candidate's profile stays untouched, so there they are only with the CV.
- **Tested** with fake data: existing candidate (45, file 13, long notes) and new candidate (46, file 14). **Not yet tested:** a real submission from the site.
