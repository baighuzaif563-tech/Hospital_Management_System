# Hospital Management System — Project Plan

## 1. Project Details

- **Project Name:** Hospital Management System
- **Project Type:** Individual Project-Based Learning (PBL)
- **Project Start Date:** 21 October 2026
- **Planned End Date:** 27 October 2026
- **Programming Language:** Java
- **Backend:** Spring Boot
- **Frontend:** HTML, CSS, Bootstrap, Thymeleaf
- **Database:** MySQL
- **Project Management Tool:** JIRA
- **Version Control:** Git and GitHub

## 2. Problem Statement

Managing patient records and hospital appointments manually can be time-consuming and may lead to errors. The Hospital Management System aims to provide a simple application to maintain patient information and manage hospital appointments in an organized way.

## 3. Project Objectives

1. Develop a simple Hospital Management System using Java.
2. Manage patient information efficiently.
3. Allow users to book and manage hospital appointments.
4. Validate user inputs to reduce errors.
5. Store and retrieve information using a database.
6. Test both modules and record defects.
7. Use JIRA to manage project tasks and track progress.

## 4. Selected Modules

### Module 1: Patient Management

**Description:** This module manages patient information.

**Planned Features:**
- Register a new patient.
- View all registered patients.
- Search patients by ID or name.
- Update patient information.
- Validate required fields and input values.

### Module 2: Appointment Management

**Description:** This module manages appointments for registered patients.

**Planned Features:**
- Book an appointment for a registered patient.
- View scheduled appointments.
- Reschedule appointments.
- Cancel appointments.
- Validate appointment date and patient information.

## 5. Technology Stack

- Java for programming.
- Spring Boot for backend development.
- HTML, CSS, Bootstrap and Thymeleaf for the user interface.
- MySQL for database management.
- JIRA for project planning, task tracking and bug tracking.
- Git and GitHub for version control and source code management.
- JUnit and manual testing for testing the application.

## 6. Seven-Day Development Schedule

| Day | Planned Activities |
|---|---|
| Day 1 — 21 Oct | Project planning, GitHub setup, documentation and JIRA setup |
| Day 2 — 22 Oct | Create Spring Boot Maven project and wrapper; add Web, JPA, MySQL and Validation; define Patient and Appointment entities; verify entity constraints and MySQL startup |
| Day 3 — 23 Oct | Patient Management module development |
| Day 4 — 24 Oct | Appointment Management module development |
| Day 5 — 25 Oct | Test case preparation and testing |
| Day 6 — 26 Oct | Bug fixing, integration and retesting |
| Day 7 — 27 Oct | Final verification, documentation and demonstration |

## 7. Testing Plan

Both selected modules will be tested using documented test cases.

Testing will include:
- Functional testing.
- Input validation testing.
- Boundary value testing where applicable.
- Unit testing where applicable.
- Integration testing where applicable.

The expected result, actual result and test status will be recorded for each executed test case.

## 8. Defect Management

JIRA will be used to record defects found during testing. Each defect will include its description, steps to reproduce, priority or severity, status and resolution.

Fixed defects will be retested to verify that the issue has been resolved.

## 9. Project Management Using JIRA

JIRA will be used to manage:
- Project requirements.
- Epics and user stories.
- Tasks and subtasks.
- Sprint planning.
- Task assignments and status updates.
- Bugs, fixes and retesting.

## 10. Progress Log

- **Day 1:** GitHub repository created and opened in VS Code. Project planning and initial JIRA setup documented.
- **Day 2:** Spring Boot 4.0.0 project and Maven Wrapper are set up under `Src/Main` with the requested dependencies. Patient and Appointment entities are implemented; all 3 entity validation/relationship tests pass. `spring-boot:run` was attempted but could not connect to MySQL at `localhost:3306`; application startup and database-backed tests remain unverified until MySQL is available.

This log will be updated as project activities are completed.

## 11. Expected Outcome

The expected outcome is a working Hospital Management System containing Patient Management and Appointment Management modules, supported by test cases, defect tracking, source code and project documentation.

## 12. Note

This document describes the planned project scope and schedule. Actual implementation, testing and completion status will be updated as work progresses.