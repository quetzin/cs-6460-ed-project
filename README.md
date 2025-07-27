# cs-6460-ed-project
# 🎮 Equity Gamification Design Toolkit

This is a Flask-based web application that guides educators through designing gamified learning activities with an emphasis on **equity**, **inclusion**, and **cultural responsiveness**.

---

## 🌐 Features

- User login interface (with dummy credentials)
- "Create Account" UI (UI only — no backend functionality)
- Step-by-step toolkit flow:
  - Select gamification elements
  - Customize elements with equity-centered rationales
  - Complete an equity reflection checklist
- Clean, responsive interface using HTML/CSS
- Session-based navigation and data persistence

---

## 🛠️ Requirements

- Python 3.7+
- `pip` (Python package manager)

### 📦 Python Dependencies

Install them using:

```bash
pip install -r requirements.txt
```

Or manually install:

```bash
pip install Flask
```

---

## 🚀 How to Run the App

1. **Clone the repository or download the files.**

2. **Navigate to the project directory**:

```bash
cd equity-gamification-toolkit
```

3. **Run the Flask app**:

```bash
python app.py
```

4. Open your browser and go to:  
   `http://127.0.0.1:5000`

---

## 👤 Login Credentials

Use the following credentials to log in:

- **Username:** `admin`  
- **Password:** `password123`

The app will recognize this user and display a greeting after login.

> The **"Create Account"** page is for UI purposes only and does not currently store account data.

---

## 📁 File Structure

```
.
├── app.py                     # Main Flask backend
├── templates/
│   ├── landing.html
│   ├── login.html
│   ├── create_account.html
│   ├── select_elements.html
│   ├── customize_elements.html
│   └── equity_checklist.html
└── static/                    # (Optional for custom CSS or images)
```

---

## 📌 Notes

- All data is stored in Flask sessions for the duration of the session (not persistent).
- This app is meant as a **design prototype** or **concept demonstration**.
- You can extend it by:
  - Adding database support (e.g., SQLite, PostgreSQL)
  - Enabling user registration
  - Storing and retrieving past designs

---

## 📃 License

This project is shared for educational and prototype purposes.  
You are welcome to extend and build upon it.

---

## ✨ Acknowledgments

Developed to support equitable instructional design in gamified learning environments.
