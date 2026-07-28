# HireSense - AI Recruitment Management System

## Overview

HireSense is an AI-powered Recruitment Management System developed using Python, CustomTkinter, and MySQL. It helps HR teams manage job postings, candidates, applications, resume parsing, recruitment analytics, and hiring recommendations through an interactive desktop application.

---

## Features

- Secure Login System
- Recruitment Dashboard
- Job Management
- Candidate Management
- Application Management
- Resume Parser (PDF/DOCX)
- AI Candidate Recommendation
- Recruitment Analytics
- Report Generation (CSV)
- Search Functionality

---

## Technologies Used

- Python
- CustomTkinter
- MySQL
- Pandas
- Matplotlib
- PDFPlumber
- Python-docx

---

## Project Structure

```
HireSense/
│
├── main.py
├── login.py
├── dashboard.py
├── jobs.py
├── candidates.py
├── applications.py
├── analytics.py
├── reports.py
├── recommendation.py
├── resume_parser.py
├── database.py
├── theme.py
├── utils.py
├── requirements.txt
├── README.md
│
├── reports/
├── resumes/
├── logs/
```

---

## Database

Database Name:

```
hiresense_db
```

Tables Used:

- users
- jobs
- candidates
- applications1

---

## Main Functionalities

### Dashboard

- Recruitment statistics
- Candidate summary
- Hiring status
- Graphical analytics

### Jobs

- Add Job
- Update Job
- Delete Job
- Search Job

### Candidates

- Add Candidate
- Update Candidate
- Delete Candidate
- Search Candidate

### Applications

- Manage applications
- Track application status
- Candidate-job mapping

### Resume Parser

- Read PDF resumes
- Read DOCX resumes
- Extract:
  - Name
  - Email
  - Phone Number
  - Skills
  - Experience
  - Education

### Analytics

- Candidate Source Analysis
- Application Status Analysis
- Experience Distribution

### Reports

- Export Candidates Report
- Export Jobs Report
- Export Applications Report

---

## How to Run

1. Install dependencies

```
pip install -r requirements.txt
```

2. Create MySQL Database

```
hiresense_db
```

3. Import SQL tables

4. Run

```
python main.py
```

---

## Future Enhancements

- AI Resume Ranking
- Interview Scheduling
- Email Notifications
- Machine Learning Candidate Prediction
- Recruiter Dashboard

---

## Developed By

**Sreeja**

B.Tech Information Technology

Vardhaman College of Engineering