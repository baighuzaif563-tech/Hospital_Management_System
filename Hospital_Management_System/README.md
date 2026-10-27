# Hospital Management System

## Project Overview

The Hospital Management System is an individual Project-Based Learning (PBL) project developed using Java. The aim is to manage basic hospital patient records and appointments in a simple and organized way.

## Problem Statement

Managing patient details and hospital appointments manually can be time-consuming and may lead to errors. This project aims to provide a simple application to register patients, maintain their details, and manage appointments.

## Project Objectives

- Register and manage patient details.
- Book and manage hospital appointments.
- Validate user inputs.
- Store and retrieve data using a database.
- Test both modules and track defects using JIRA.

## Modules

### 1. Patient Management
- Register a new patient.
- View registered patients.
- Search for patients.
- Update patient details.
- Validate patient information.

### 2. Appointment Management
- Book appointments for registered patients.
- View appointments.
- Reschedule appointments.
- Cancel appointments.
- Validate appointment information.

## Technology Stack

- Language: Java
- Backend: Spring Boot
- Frontend: HTML, CSS, Bootstrap, Thymeleaf
- Database: MySQL
- Project Management: JIRA
- Version Control: Git and GitHub
- Testing: JUnit and manual test cases

## Seven-Day Development Plan

| Day | Planned Work |
|---|---|
| Day 1 | Project planning, README, GitHub setup and JIRA setup |
| Day 2 | Spring Boot setup and database design |
| Day 3 | Patient Management module |
| Day 4 | Appointment Management module |
| Day 5 | Test cases and test execution |
| Day 6 | Bug fixing, integration and retesting |
| Day 7 | Final verification, documentation and demonstration |

## Project Management

JIRA will be used to manage requirements, epics, user stories, tasks, sprint progress and defects.

## Testing

Both modules will be tested using documented test cases. Actual results, defects and retesting evidence will be recorded as the implementation progresses.

## Day 2 — Backend Foundation

The Spring Boot project is being added under `Src/Main` with Maven Wrapper, Spring Web, Spring Data JPA, MySQL Driver and Validation. The initial data model defines `Patient` and an `Appointment` that must reference a patient.

The application uses MySQL configuration from environment variables. Create the `hospital_management_system` database and configure `DB_URL`, `DB_USERNAME` and `DB_PASSWORD` before starting the application. No database password is stored in this repository.

In MySQL Workbench, create the database with:

```sql
CREATE DATABASE hospital_db;
```

From PowerShell:

```powershell
cd Src\Main
.\mvnw.cmd test
$env:DB_URL = "jdbc:mysql://localhost:3306/hospital_db"
$env:DB_USERNAME = "root"
$env:DB_PASSWORD = Read-Host "MySQL password"
.\mvnw.cmd spring-boot:run
```

The patient list, search, registration and edit pages use Thymeleaf templates. The test command checks entity validation and the required patient relationship. Three entity tests currently pass. Database-backed startup and persistence still require a configured local MySQL server and `DB_PASSWORD`.

## Current Status

Day 1 planning and repository setup are complete. Day 2 backend setup and database design are in progress; patient and appointment REST endpoints are planned for later days.

## Note

This project is being developed for academic PBL purposes. The modules and technologies described above represent the planned scope; implementation and testing status will be updated as work is completed.



cd .\Hospital_Management_System\Src\Main
$env:DB_PASSWORD = Read-Host "MySQL password"
.\mvnw.cmd spring-boot:run


After the app starts successfully, open http://localhost:8080/patients.

Click Register patient to add a patient.
Click Appointment management to view appointments, or go directly to http://localhost:8080/appointments.
Click Book appointment there to schedule one for a registered patient.