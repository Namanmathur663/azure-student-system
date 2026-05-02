# 🎓 Azure Student Management System

> **Experiment 3: Deploy Flask Web App on Azure App Service**

A complete **Student Management System** built with Python Flask and deployed on **Microsoft Azure**.

---

## ✨ Features

- ➕ Add Students (name, email, course, year, grade)
- 👥 View All Students
- 🔍 Search by Name or Course
- 📊 Statistics Dashboard
- ☁️ Azure-Ready (health check, startup config)
- 📱 Responsive UI

---

## 🚀 Quick Start (Local)

```bash
cd C:/Users/Naman/Desktop/azure-student-system
pip install -r requirements.txt
python app.py
```

Then open: `http://localhost:8000`

---

## ☁️ Deploy to Azure

1. **Create Azure Web App**
   - Portal → App Services → Create → Web App
   - Runtime: Python 3.12, OS: Linux

2. **Connect GitHub**
   - Deployment Center → GitHub → Select repo

3. **Set Environment Variable**
   - `WEBSITES_PORT` = `8000`

4. **Browse!** Your app is live!

---

## 📁 Project Structure

```
azure-student-system/
├── app.py              # Main Flask app
├── requirements.txt    # Dependencies
├── startup.txt        # Gunicorn config
├── README.md         # This file
├── templates/        # HTML pages
│   ├── base.html
│   ├── index.html    # Home/Add/View
│   ├── search.html
│   ├── stats.html
│   └── about.html
└── static/
    └── style.css
