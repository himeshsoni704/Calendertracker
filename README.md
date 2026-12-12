# Summer 2027 Internship HQ — research dashboard (12 December 2026)

## Contents
- `index.html`: single-file offline research internship dashboard, with all data embedded.
- `data.json`: original 130 leads retained plus added Russian/Asian alternatives; each record has a date audit field.
- `date_audit.csv`: date and eligibility review status for every research lead.
- `monitor_targets.json`: all official research programme URLs for automatic page-change checks.
- `monitor.py` and `.github/workflows/monitor.yml`: daily monitoring of official-page text.
- `updates.json`: last observed checks and unverified change signals.

## IMPORTANT accuracy statement
The existing 130 research leads were all preserved and given an explicit per-record date-review status. Only selected official programme pages were independently inspected. The dashboard DOES NOT claim that all 130 programme dates have been verified. A blank deadline means not confirmed, not no deadline. Some entries represent institutions, not actual open 2027 placements. Russia/other-country additions are also marked by evidence class.

## Run
Open `index.html` locally. Search, filter and update status. Browser storage saves progress for that browser profile. Use Export Progress regularly. The offline HTML will not fetch live data from the internet and cannot monitor changes while closed.

## New GitHub repository (manual creation required)
The connected GitHub integration does not expose a repository-creation action. To get a *new repository*, create an empty public repository named `summer-2027-internship-hq` on https://github.com/new. Then in the extracted folder, run:

```bash
git init
git branch -M main
git add .
git commit -m "Build 2027 internship research dashboard and monitoring"
git remote add origin https://github.com/YOUR_USERNAME/summer-2027-internship-hq.git
git push -u origin main
```

In GitHub Settings → Pages select **Deploy from a branch**, **main / root**. Under Actions enable workflows and check repository Settings → Actions → General → Workflow permissions: **Read and write** if needed to commit `updates.json`. This workflow performs daily *website change detection*, not official deadline extraction or verified date updates. GitHub Pages serves the new `updates.json`; refresh the dashboard to see changes. GitHub scheduled jobs may be delayed, disabled, blocked by anti-bot pages, or eventually paused for repo inactivity.

## Privacy
Progress is stored locally in your own browser, not sent to GitHub. The workflow fetches only public links.

## Caveats
- Website changes can be false positives; check actual official source before updating a deadline.
- A static site cannot independently verify new dates.
- Some programmes are not undergraduate-eligible (e.g. RIKEN R-CCS FY2027 PhD intern, ITMO named MSc/PhD route).
- Russia travel, payments, visa, institutional collaboration and sanctions restrictions should be verified before committing.
