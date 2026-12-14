# ServiceFlow CRM engineering case study

[Project overview](README.md) · [Mobile calendar](screens/calendar-360.png) · [Technicians](screens/technicians-1280.png) · [Work queue](screens/jobs-1280.png)

## How a request reaches a company record

```mermaid
flowchart LR
    A[React client] --> B[Express API]
    A --> C[Clerk sign-in]
    B --> D[Identity and staff access check]
    D --> E[(Company PostgreSQL database)]
```

A verified sign-in establishes identity. The API checks whether that identity has an active local staff record. In the local pilot, a new Google sign-in reached the denial screen. Registering the verified account as the first administrator allowed access. The denial appeared in the activity log.

The public-facing tour consists of static screenshots. A separate read-only demo uses fictional data. A live installation uses its own database with a restricted runtime role. Startup checks validate the database mode and privileges.

## Reproducible acceptance scenario

| Action in a local installation | Expected observation |
| --- | --- |
| Create a job at JOD 150 and link a visit | One active job and one scheduled visit |
| Move the job through Scheduled and In Progress | The history retains the sequence and notes |
| Save JOD 140 as final and complete the job | Zero open estimate and JOD 140 completed this month |
| Mark the visit completed | The scheduled visit count falls to zero |
| Create an open follow-up due today | The due-soon list includes it |
| Restart the application | The previously saved records remain available |

One job may require several visits. Closing the job leaves the visit status unchanged. A useful improvement would prompt the dispatcher to review any scheduled visits when closing a job.

The CSV expresses JOD in fils. The verified export stored 150000 estimated and 140000 final. A separate human-readable export would avoid ambiguity for spreadsheet users.

## Verification boundaries

The RC4 report recorded 16 script, 20 domain, 141 database, 222 API and 139 frontend tests, plus 37 browser scenarios. These results refer to the private build. The manual pilot tested one workflow. Restart persistence does not establish disaster recovery. Production rollout requires company-specific authentication settings, HTTPS, alert delivery, off-host restore verification and independent review, including the inline-style CSP finding.
