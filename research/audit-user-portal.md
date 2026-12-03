# User portal and endorsement audit

**Screenshots:** Shamsi Brinn, 2025, logged in to Shamsi's own account\
**Written up:** December 2026, from the screenshots, with Claude\
**Purpose:** Record the user portal (registration, login and the account pages) and how a new author gets endorsed, as they were when the screenshots were taken, to compare against when they are rebuilt with the design system.

Usernames, email addresses, submission IDs, endorsement codes and the app version are blurred in the screenshots. Account Home shows a "QA TICKET" button and a version line, so the logged-in screens may come from a test server rather than arxiv.org. That would also explain screen 8, where a submission expires on 2026-06-01: on arxiv.org, where incomplete submissions expire after two weeks, that date would place the screenshots in May 2026.

**See also:** [`audit-visual.md`](audit-visual.md), *Accounts and Login*, which describes these pages as an emerging style that was still in progress.

## The journey map

[Shamsi's Miro board](https://miro.com/app/board/o9J_lXJKSOs=/?moveToWidget=3458764644037390060&cot=14) maps a new author's way from registering to a first submission, with sticky notes on the problems and proposals at each step. It records how things worked then and is not a current guide. A new author who registers and starts a submission is stopped if they have no endorsement, and the map follows three ways forward, each ending with a return to the submission:

1. **Complete your academic credentials:** finish the registration, add an academic web address, and wait for arXiv to validate it.
2. **Claim ownership of your papers:** learn about paper ownership, then claim a paper with its paper password or without it. A proposal on the map: prompt the submitter for the password.
3. **Manual endorsement,** the only way for an author without an academic email address: receive the endorsement email (screen 9), find an endorser and their email address, send them a request, and wait.

Notes on the board about the manual path: the email tries to be both information for the author and the message to forward, and a forwarded copy may be marked as spam; a shorter, less prescriptive version is proposed. Finding an endorser's email address is too easy, and the page that shows it uses Google's reCAPTCHA, which is not fully accessible.

---

## Summary

| # | Screen | Header | What it shows |
|---|---|---|---|
| 1 | Register | Dark, logged out | The registration form, every required field in its error state |
| 2 | Please log in | Dark, logged out | An alert and two buttons: Go to arXiv, Log in |
| 3 | Log in | Red, under the funders' bar | The login form and Register for the first time |
| 4 | Log in, wrong password | Red, under the funders' bar | The login form with "Invalid username or password." |
| 5 | Account Home | Dark, logged in | Summaries of submissions, owned works and user information |
| 6 | Works You Own | Dark, logged in | Owned papers, the two ways to claim ownership, ownership requests |
| 7 | Endorse | Dark, logged in | The first of four steps to give an endorsement |
| 8 | Manage Submissions | Dark, logged in | One submission in progress, none submitted |
| 9 | Endorsement request email | — | The email a new author forwards to an endorser |

---

## Screen by screen

### 1. Register

- **Header:** Dark, logged out. Breadcrumb: arXiv › Account Home › Register.
- **What it shows:** "Create your arXiv account", with Account Credentials (email, username, password twice, with the password requirements as a numbered list) and the start of User Information, which opens with a bold paragraph on misrepresenting identity or affiliation. Every required field is empty, red and shows an error, such as "Please enter your email".

![Registration form with every required field in its error state](user-portal-screenshots/user-portal-1-registration.png)

### 2. Please log in

- **Header:** Dark, logged out. Breadcrumb: arXiv › Account Home › Please Log In.
- **What it shows:** A blue information alert, "You need to be logged in to your arXiv account to see this page", and two buttons: Go to arXiv (outline) and Log in (light blue).

![Please log in page with an information alert and two buttons](user-portal-screenshots/user-portal-2-login-redirect.png)

### 3. Log in

- **Header:** The black funders' bar with a Donate button, then the red band with the logo.
- **What it shows:** "Login to arXiv.org", a shaded notice that the privacy policy has changed, a fieldset "If you're already registered" with username or email, password, Sign In, Remember me and Forgot Password?, then "If you've never logged in to arXiv.org" and Register for the first time.

![Login page under the red header](user-portal-screenshots/user-portal-3-login.png)

### 4. Log in, wrong password

- **Header:** The black funders' bar, then the red band.
- **What it shows:** The login page after a failed attempt: both labels in red, and "Invalid username or password." under the username field.

![Login page with the invalid username or password error](user-portal-screenshots/user-portal-4-login-error.png)

### 5. Account Home

- **Header:** Dark, logged in, with a second row: Submissions, Works You Own, Endorse, Moderation, Administration, and the user's name. Breadcrumb: arXiv › Account Home.
- **What it shows:** Three boxes. Submission Summary: Start New Submission, Manage Submissions, one submission in progress, an empty table of pending submissions. Works You Own Summary: a table of two papers with a pager, and Manage Works You Own. User Info Summary: name, email, username, ORCID, default category, affiliation, arXiv author ID, and Manage User Info.

![Account Home with submission, works and user information summaries](user-portal-screenshots/user-portal-5-account.png)

### 6. Works You Own

- **Header:** Dark, logged in. Breadcrumb: arXiv › Account Home › Works You Own.
- **What it shows:** A table of the two papers the account owns, the two Claim Ownership buttons (with a paper code, without one) with an explanation under each, and an empty Your Ownership Requests table.

![Works You Own with the owned papers and the ownership requests table](user-portal-screenshots/user-portal-6-works.png)

### 7. Endorse

- **Header:** Dark, logged in. Breadcrumb: arXiv › Account Home › Enter Endorsement Code.
- **What it shows:** "Giving an endorsement", then "Endorsing", then a vertical stepper: Enter Endorsement Code, Review Endorsement Details, Make Endorsement Decision, Complete Endorsement. The first step is open, with an empty code field marked "Empty", Continue (disabled) and Back.

![Endorse page with a four-step stepper](user-portal-screenshots/user-portal-7-endorse.png)

### 8. Manage Submissions

- **Header:** Dark, logged in. Breadcrumb: arXiv › Account Home › Manage Submissions.
- **What it shows:** Counts ("1 submission in progress", "No pending submissions"); a Submission in Progress table with identifier, title, status ("Incomplete: User has not submitted"), expiry date, and edit and delete icons; How to prepare for submission; and an empty Already Submitted table.

![Manage Submissions with one submission in progress](user-portal-screenshots/user-portal-8-submissions.png)

### 9. Endorsement request email

- **What it shows:** The email arXiv sends a new author who needs an endorsement: "arXiv endorsement request from Shamsi Brinn", from help@arxiv.org, asking the author to forward it to an endorser for math.CT, with a link and an endorsement code (blurred). The board's notes on this email are under *The journey map*, above.

![Endorsement request email with the link and code blurred](images/thumb-email.png)
