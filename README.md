CareerLaunch v0.9

A clean, modular Job Marketplace Web Application built with Python + Streamlit + SQLite, following a strict rule-based Product Requirements Document (PRD).

No AI. No ML. No scoring.
Just transparent, predictable, human-readable logic.

<div align="center">
🔍 Job Seekers • 🏢 Recruiters • 🧩 Modular Architecture • 💾 SQLite Persistence
</div>
🌟 Overview

CareerLaunch v0.9 is a simple, pragmatic job marketplace platform designed to demonstrate clean software architecture without unnecessary complexity.

This project emphasizes:

Modular service-oriented backend

Clear separation of concerns

Simple Streamlit frontend

SQLite persistence layer

Rule-based operations (no ranking, no AI/ML)

Extensibility for future versions (v1.0 → v2.0)

Every function in this app performs exactly one job, making this a great starter template for small SaaS ideas, prototypes, or instructional demos.

🚀 Features
👤 Job Seekers

Register & login securely (SHA-256 hashed passwords)

View personal dashboard

Search jobs with:

Keyword search (title/description)

Filters: location, job type, salary range

View detailed job postings

Apply to jobs (with note + resume text)

Track all submitted applications

View application status (submitted / shortlisted / rejected / hired)

🏢 Recruiters

Register & login

Dedicated dashboard displaying:

All jobs they posted

View counts per job

Applicant counts

Post new jobs

View applicants for each job

Update applicant status (fully rule-based)

🧩 Architecture Highlights
Streamlit UI  →  Service Layer  →  Storage Backend (SQLite)
                   ↑
              Activity Logging

✔ Frontend (Streamlit)

Each page is its own file

Navigation controlled with st.session_state and switch_page()

Zero business logic inside UI files

✔ Service Layer

Authentication (auth_service)

Job posting & searching (job_service)

Applying & applicant management (application_service)

User profile updates (user_service)

Event logging (activity_log_service)

Storage abstraction (storage_backend)

Each service is independent and testable.

✔ Storage (SQLite)

Auto-created database

Job postings, users, applications, logs

Easily replaceable with Postgres/MySQL later

📁 Project Structure
careerlaunch/
│
├── app.py                     
├── README.md
├── requirements.txt
│
├── data/                      # SQLite DB (auto-created, ignored by Git)
├── logs/                      # Log file (ignored by Git)
│
├── services/
│   ├── auth_service.py
│   ├── user_service.py
│   ├── job_service.py
│   ├── application_service.py
│   ├── activity_log_service.py
│   └── storage_backend.py
│
├── utils/
│   ├── logging_utils.py
│   └── password_utils.py
│
├── pages/                     # Streamlit UI pages
│   ├── 01_🔐_Login_Register.py
│   ├── 02_Job_Seeker_Dashboard.py
│   ├── 03_Job_Search.py
│   ├── 04_Job_Detail.py
│   ├── 05_Apply_To_Job.py
│   ├── 06_My_Applications.py
│   ├── 07_Recruiter_Dashboard.py
│   ├── 08_Post_Job.py
│   └── 09_Applicant_List.py
│
└── tests/
    ├── test_auth_service.py
    ├── test_job_service.py
    └── test_application_service.py

🛠️ Installation
1. Clone the repository
git clone https://github.com/<your-username>/careerlaunch.git
cd careerlaunch

2. Install dependencies
pip install -r requirements.txt

3. Run the app
streamlit run app.py


Streamlit will open the UI in your browser.

🧪 Running Tests

All backend services come with small runnable test scripts.

python -m tests.test_auth_service
python -m tests.test_job_service
python -m tests.test_application_service


These ensure the service layer works independently of the UI.

🛡️ No Machine Learning. No Black Box Logic.

Every operation — search, filtering, status updates — is rule-based and intentionally simple.

This makes the code:

predictable

transparent

easy to reason about

great for teaching or onboarding

🔮 Roadmap (Future Enhancements)
v1.0 Ideas

Edit job postings

Archive closed jobs

Recruiter profile editing

Pretty date formatting

Cleaner navigation / layout

v2.0 Ideas

File uploads for resumes

Notifications (email/SMS)

Basic analytics dashboard (still rule-based)

Multi-recruiter organizations

🤝 Contributing

Pull requests welcome!
Keep everything:

Modular

Simple

Rule-based

PRD-aligned

No ML / no recommendation engines

📄 License

MIT License — feel free to modify and reuse.

🎉 Final Notes

CareerLaunch v0.9 demonstrates how software should be built:

Small

Modular

Extensible

Easy to read

Easy to test

Easy to change