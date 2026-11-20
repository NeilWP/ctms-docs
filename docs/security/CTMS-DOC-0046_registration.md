---
doc_id: CTMS-DOC-0046
title: "Registration through the shared Node auth package"
doc_type: techspec
channel: security
version: "0.1"
status: DRAFT
owner: GLOBALADMIN
created: 2026-11-20
migrated_from: "Reverse-engineered from OPED and Sportgramme Node APIs, @nrgpix/api-auth and the OPED Auth schema snapshot"
---

# Registration through the shared Node auth package

## 1. Purpose and scope

This document records how registration works today in OPED and Sportgramme, so that CTMS can register its users the same way. It is a reverse-engineered record of existing software, written from the code of those two sites and of the shared packages they use. It is a dependency record, not a CTMS design: the registration code is not written under the CTMS standards and is not governed by them. Where CTMS must add to it, that is stated in section 8.

CTMS does not use nrgCore for this. Registration is served by a Node API that runs beside the site, using the shared package `@nrgpix/api-auth`, and stores its data in SQL Server on Webland.

## 2. Where the pieces are

**Table 0046.1. Pieces of the registration function**

*Provides: Each piece that takes part in registration, where it lives, who owns it, and whether CTMS already has it.*

| No. | Piece | Where it lives | CTMS has it |
| --- | --- | --- | --- |
| 1 | Register and verify screens | `src/auth` in the site's React app (AuthWidget, register, verify and reset controllers, the auth client) | Yes, the same files are already in the CTMS React app |
| 2 | Gateway | The BFF passes the call through to the site's API and adds nothing to registration | Not confirmed |
| 3 | Site Node API | A `server` folder with `server.js`, `config.js` and an interop catalogue, deployed to the Webland host | No |
| 4 | Shared auth package | `@nrgpix/api-auth`, with the shared core, interop and mail packages, installed from the shared folder | Not installed for CTMS |
| 5 | Database | The `Auth` schema, cloned into the site's own database by the clone tool | Not confirmed in the CTMS database (nrgpi_medteccomp) |
| 6 | Mail | A sending account and mail server chosen by site key | No CTMS entry |

## 3. How a person registers

**Figure 0046.1. Registration and email verification**

*Provides: The calls between the browser, the Node API, the database and the mail server from the register form to an active account.*

```mermaid
sequenceDiagram
  participant B as Browser
  participant A as Node API
  participant D as SQL Server Auth schema
  participant M as Mail server
  B->>A: POST /api/v1/auth/register (UserName, Email, Password) with SITE-KEY
  A->>A: Hash the password with Argon2id
  A->>D: Auth.usp_SEC_02_01_Register
  D-->>A: 200 with new user and verification token, or 409 if name or email is taken
  A->>M: Welcome email with the verify link
  A-->>B: Registration successful, please verify your email
  B->>A: POST /api/v1/auth/verify (token from the link)
  A->>D: Auth.usp_SEC_04_01_VerifySiteUserEmail
  D-->>A: 200, account active
  A-->>B: Email verified
```

**Table 0046.2. Steps of registration**

*Provides: Each step of registration, what it checks and what it writes, so that the behaviour CTMS inherits is known.*

| No. | Step | What it does | What is written |
| --- | --- | --- | --- |
| 1 | Form | The screen asks for user name, email (typed twice) and password, and checks that the emails match and the password is at least 8 characters | Nothing |
| 2 | Site key | Every call carries a SITE-KEY header; the API maps it to the site's own database key | Nothing |
| 3 | Hash | The Node API hashes the password with Argon2id (64 MB memory, 3 passes, 1 lane, 16-byte random salt, 32-byte hash) before it reaches the database | Nothing |
| 4 | Register | The procedure trims and lowercases the email and user name, refuses with 409 if either exists, otherwise creates the user as inactive and unverified with a one-time verification token and stores the password hash, in one transaction | A row in the site user table and a row in the password table |
| 5 | Welcome email | The API sends a link of the form `<site address>/verify-email?token=<token>` from the sending account set for the site key | Nothing |
| 6 | Verify | The link opens the verify screen, which posts the token; the procedure marks the email verified, sets the user active, clears the token, and answers 400 if the token is unknown or used | The user row is updated |
| 7 | Role | The API passes the site's default role (id 3, SITEUSER) with the verify call; where that role is granted is not clear from the procedure in the snapshot and must be checked in the target database | To be confirmed |
| 8 | Sign in | After verification the person signs in: password checked against the hash, a 60-minute session and a 24-hour refresh token are issued, and the role matrix is returned | Session and refresh token rows |

Password reset follows the same pattern: a reset request creates a token and emails a link, and a completed reset writes a new hash. An unknown email gets the same answer as a known one, so the form cannot be used to discover who has an account.

## 4. What is stored

The `Auth` schema holds 17 tables, including the site user, the password and its audit, the password reset token, the session and refresh token, the role and user-role tables, the access policy and its decision audit, capabilities, divisions, resources, the user matrix and the trust matrix. Registration writes only the site user and password tables. The default roles seeded are GLOBALADMIN (1), SITEADMIN (2) and SITEUSER (3); a new user has no capabilities until someone grants them.

## 5. Where it runs

1. The site's Node API is configured by a settings file shipped with it: the site key to database key map, the database server and login, the site address used in emails, the default role id, and the mail accounts and servers by site key. The settings file is not in the code repository.
2. OPED and Sportgramme each run their own API on the Webland host and reach their own database on Webland's SQL Server. Each site has its own database; the control database RDB0 is not used for users.
3. For CTMS the database is nrgpi_medteccomp (database key RDB8). The registration API for CTMS does not exist yet.

## 6. How CTMS differs from the two sites

**Table 0046.3. Differences that matter for CTMS**

*Provides: Where the inherited registration behaviour does not meet what CTMS has already decided, so each gap can be settled before registration is built.*

| No. | Matter | What the inherited function does | What CTMS has decided | Gap |
| --- | --- | --- | --- | --- |
| 1 | Who may register | Anyone with an email address can create an account | Human accounts are invited or approved (CTMS-DOC-0012) | Open signup is not wanted for CTMS; needs an approval step |
| 2 | Verification token | The register reply includes the verification token, so the browser receives it as well as the email | Identity must be proved by the mailbox | The token must be removed from the reply or the email proves nothing |
| 3 | Multi-factor | None in the package | Required for all human accounts (CTMS-DOC-0012) | Must be added |
| 4 | Roles | GLOBALADMIN, SITEADMIN, SITEUSER | The CTMS roles in CTMS-DOC-0007 (LIBRARIAN, RESEARCHER, CLINICIAN, TRIAL_MANAGER, TRIAL_ADMIN, DATA_MANAGER, SITE_ADMIN, GLOBALADMIN) | The roles must be seeded and mapped |
| 5 | Audit | A password audit and an access decision audit | A hash-chained audit trail for every grant and sign-in (CTMS-DOC-0012) | Must be connected to the CTMS trail |
| 6 | Platform access document | CTMS-DOC-0012 says single sign-on through the nrgCore auth | Registration uses a Node API, not nrgCore | CTMS-DOC-0012 section 3 should be corrected |
| 7 | Mail | Accounts and servers by site key, kept in a settings file | An account for CTMS, held outside the code | A CTMS sending account is needed |
| 8 | Wording | The code and screens use user and subject terms from other sites | Subject, never patient | Screens must be checked |

## 7. Dependency position

1. CTMS depends on the shared packages and the cloned `Auth` schema as they are. They are maintained outside CTMS and are not changed from CTMS work.
2. CTMS adds only what sits around them: its settings file, its database clone, its role seed, its screens and its approval step.
3. Any change CTMS needs inside the shared package, such as removing the token from the reply, is a change to a package that other sites also use, and is decided and tested for those sites too.

## 8. Open items

1. Decide open signup with email verification, or invite or approval, for each type of CTMS user (the inherited function supports only open signup).
2. Fix the token in the register reply before any CTMS use, and decide who owns that change in the shared package.
3. Confirm whether the `Auth` schema is already cloned into nrgpi_medteccomp, and clone it through the clone tool if not.
4. Confirm where the default role is granted at verification.
5. Decide how multi-factor is added, and where the CTMS audit trail connects.
6. Seed and map the CTMS roles, and correct CTMS-DOC-0012 section 3.
7. Create the CTMS Node API and its deployment, and the CTMS mail account, outside the standards, as a dependency.
8. Check whether the BFF is in the CTMS path.
