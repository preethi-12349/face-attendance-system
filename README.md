# 📸 FaceAttend — AI-Powered Attendance System

A full-stack face recognition attendance system built with **Flask**, **SQLAlchemy**, **OpenCV**, and the **face_recognition** library (dlib-based). Built as a Final Year Project.

---

## 🚀 Features

| Feature | Details |
|---|---|
| 🔐 Auth | Secure register / login with hashed passwords |
| 🎓 Students | Add students with face photo or webcam capture |
| 🏫 Departments | Manage departments and subjects |
| 📸 Face Recognition | Real-time webcam recognition using dlib |
| ✋ Manual Entry | Fallback manual attendance with one-click all-present/absent |
| 📊 Reports | Per-subject reports, charts, attendance % per student |
| 📥 Excel Export | One-click `.xlsx` export with pandas + openpyxl |
| 🗃️ Database | SQLite (dev) / PostgreSQL (prod) via SQLAlchemy |

---

## 🗂 Project Structure

```
attendance_system/
├── app/
│   └── __init__.py          # Flask app factory
├── routes/
│   ├── auth.py              # Login / Register / Logout
│   ├── dashboard.py         # Dashboard + trend API
│   ├── students.py          # Student CRUD + face encoding
│   ├── attendance.py        # Face-rec + manual attendance APIs
│   └── reports.py           # Report generation + Excel export
├── utils/
│   └── face_engine.py       # Face encoding, recognition, snapshot save
├── templates/
│   ├── base.html            # Sidebar layout shell
│   ├── auth/                # login.html, register.html
│   ├── dashboard/           # home.html
│   ├── students/            # list.html, add.html, departments.html
│   ├── attendance/          # take.html (face-rec), manual.html
│   └── reports/             # reports.html
├── uploads/
│   ├── faces/               # .jpg face images + .npy encodings
│   └── snapshots/           # recognition screenshots
├── models.py                # User, Student, Department, Subject, Attendance
├── config.py
├── run.py                   # Entry point
├── requirements.txt
├── Procfile
└── .env.example
```

---

## ⚙️ Setup & Installation

### Prerequisites
- Python 3.9+
- CMake (required by dlib for face_recognition)
  - Windows: `pip install cmake`
  - Ubuntu: `sudo apt-get install cmake`
  - macOS: `brew install cmake`

### 1. Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/face-attendance.git
cd face-attendance
```

### 2. Create virtual environment
```bash
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

> ⚠️ `face_recognition` requires dlib which needs CMake. If installation fails, see [dlib install guide](https://gist.github.com/ageitgey/629d75c1baac34dfa5ca2a1928a7aeaf).

### 4. Configure environment
```bash
cp .env.example .env
# Edit .env and set a strong SECRET_KEY
```

### 5. Run the app
```bash
python run.py
```

Open **http://localhost:5000**

---

## 🎯 How to Use

### Step 1 — Setup
1. Register an account (teacher/admin)
2. Go to **Departments** → Add departments (e.g. "Computer Science / CS")
3. Add **subjects** from the Departments page or Take Attendance page
4. Go to **Students** → Add students with their face photos

### Step 2 — Encode Faces
- When adding a student, upload a clear frontal face photo
- Or click the camera icon on the Students list to capture via webcam
- The face encoding (128-d vector) is saved as a `.npy` file

### Step 3 — Take Attendance
- Go to **Take Attendance**, select the subject
- Click **Start Camera** — the webcam activates
- The system auto-scans every 2.5 seconds
- Detected students appear with confidence %
- Click **Mark All Detected as Present**
- Use **Mark Rest Absent** for undetected students

### Step 4 — Reports
- Go to **Reports**, select subject + date range
- View bar charts, daily trends, per-student % 
- Students below 75% are flagged in red
- Click **Export Excel** to download `.xlsx`

---

## 🤖 Face Recognition Details

- Library: `face_recognition` (dlib ResNet model)
- Encoding: 128-dimensional face vector stored as `.npy`
- Matching: Euclidean distance with threshold `0.5`
- Speed: ~0.3–0.5s per frame on CPU (faster on GPU)
- Fallback: If `face_recognition` can't install, system runs in **DEMO mode** (random matches for testing UI)

---

## 🚢 Deploy on Render / Railway

1. Push to GitHub
2. Connect repo on [render.com](https://render.com)
3. Build command: `pip install -r requirements.txt`
4. Start command: `gunicorn run:app`
5. Set environment variable: `SECRET_KEY=your-key`

> Note: Face recognition requires dlib/CMake on the server. Render's free tier supports it with `apt` packages. Add a `render.yaml` if needed.

---

## 🛠 Tech Stack

| Layer | Tech |
|---|---|
| Backend | Flask 3.0, SQLAlchemy, Flask-Login, Flask-Bcrypt |
| Face AI | face_recognition (dlib), OpenCV |
| Database | SQLite (dev), PostgreSQL (prod) |
| Charts | Plotly.js |
| Export | Pandas + OpenPyXL |
| Frontend | Vanilla HTML/CSS/JS, Outfit + JetBrains Mono fonts |

---

## 👨‍💻 Author

Built as a Final Year Project in AI/ML — Face Recognition Attendance System.
