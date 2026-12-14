# ServiceFlow CRM

**Field service management for small maintenance teams** · [Saif](https://github.com/saifMAS) · [العربية](README.ar.md)

ServiceFlow helps a dispatcher answer three questions. Who needs a visit? Which technician is going? What was the job worth when it closed?

![Dashboard with upcoming visits, follow-ups and job values from fictional records](screens/overview-1280.png)

[Engineering case study](ENGINEERING.md) · [All screenshots](screens/) · [Offline product tour](index.html)

Download the raw `index.html` file and open it in a browser for a guided tour in English or Arabic. The tour uses eight screenshots with fictional data. The application interface is in English.

## A maintenance call from start to finish

I tested the full workflow locally with a fictional air-conditioning company in Irbid, Jordan. The screenshots in this repository come from a separate read-only demo.

1. Register a customer and a primary service address.
2. Open a work order for three air conditioners, assign a technician and estimate JOD 150.
3. Book the visit in Amman time. Record the job's progress and close it at JOD 140.
4. Close the appointment separately, then schedule a customer follow-up.
5. Confirm that open estimates fall to zero, completed work totals JOD 140 and the record survives an application restart.

| Customer history | Work order |
| --- | --- |
| ![Customer and locations](screens/customer-1280.png) | ![Job detail](screens/job-detail-1280.png) |
| **Weekly dispatch** | **Follow-up tasks** |
| ![Calendar](screens/calendar-1280.png) | ![Tasks](screens/tasks-1280.png) |

## Engineering

React, Vite and TypeScript on the frontend. Express on Node.js with PostgreSQL, Drizzle and Clerk. Each company runs a separate installation and database. Technicians are scheduling records. Staff access requires a verified identity and an active local account.

I defined the commercial use case, directed AI-assisted implementation with Replit Agent and Codex, configured local authentication and tested the workflow. The RC4 release report recorded 538 passing package tests and 37 passing browser scenarios. These are historical results from the private project.

## Availability

This repository contains a portfolio case study. Application source is private. The local pilot uses test data. A customer rollout still needs deployment checks, independent security review and a verified off-host recovery path.

[Professional contact](https://www.linkedin.com/in/saif-ratib5/)
