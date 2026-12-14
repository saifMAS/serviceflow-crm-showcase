# ServiceFlow CRM

**Field service management for small maintenance teams** · [Saif](https://github.com/saifMAS) · [العربية](README.ar.md)

A customer calls about three air conditioners at one branch. The dispatcher needs the right address, an available technician and a way to track the final price against the estimate. ServiceFlow keeps the service history on the customer record.

**[Discuss a pilot with Saif](https://www.linkedin.com/in/saif-ratib5/)** · [See the workflow](#a-maintenance-call-from-start-to-finish) · [العرض بالعربية](README.ar.md)

![Dashboard with upcoming visits, follow-ups and job values from fictional records](screens/demo-en0.png)

[Engineering case study](ENGINEERING.md) · [All screenshots](screens/) · [Offline product tour](index.html)

Download the raw `index.html` file and open it in a browser for a guided tour in English or Arabic. Switch languages to see each of the seven screens in English or right-to-left Arabic. All records in the tour are fictional. The controls navigate screenshots, so no account or server is required.

## A maintenance call from start to finish

I tested the full workflow locally with a fictional air-conditioning company in Irbid, Jordan. The screenshots in this repository come from a separate read-only demo.

1. Register a customer and a primary service address.
2. Open a work order for three air conditioners, assign a technician and estimate JOD 150.
3. Book the visit in Amman time. Record the job's progress and close it at JOD 140.
4. Close the appointment separately, then schedule a customer follow-up.
5. Confirm that open estimates fall to zero, completed work totals JOD 140 and the record survives an application restart.

| Arabic job record | English job record |
| --- | --- |
| ![Arabic job timeline and estimate](screens/demo-ar5.png) | ![Job detail](screens/demo-en5.png) |
| **Weekly dispatch** | **Follow-up tasks** |
| ![Calendar](screens/demo-ar4.png) | ![Tasks](screens/demo-en6.png) |

## What changed when I closed the job?

The open estimate fell from JOD 150 to zero and completed work rose to JOD 140. The scheduled visit count stayed at one until I closed the appointment. That distinction matters when a technician needs to come back for a second visit. A dispatcher should also see a reminder about outstanding visits before closing a job. That’s the next improvement I’d test.

## Verify the sample export

Run `python3 checks/test_export.py` from the repository root. Three tests read the [sample CSV](checks/job.csv) and check the job number, Arabic text, completion status and amounts. The export stores 140,000 fils for the final price of JOD 140.000. These checks run offline and cover only this example.

## Engineering

React, Vite and TypeScript on the frontend. Express on Node.js with PostgreSQL, Drizzle and Clerk. Each company runs a separate installation and database. Technicians are scheduling records. Staff access requires a verified identity and an active local account.

I defined the commercial use case, directed AI-assisted implementation with Replit Agent and Codex, configured local authentication and tested the workflow. The RC4 release report recorded 538 passing package tests and 37 passing browser scenarios. These are historical results from the private project.

## Availability

This repository contains a portfolio case study. Application source is private. The local pilot uses test data. A customer rollout still needs deployment checks, independent security review and a verified off-host recovery path.

## Planning a pilot

I work with small maintenance teams on dispatch workflows. For a walkthrough, [message me on LinkedIn](https://www.linkedin.com/in/saif-ratib5/) with your team size, how you book visits today and one step that takes too long. A fictional example is enough. I’ll use it to show which steps fit the current pilot and which would need custom work.
