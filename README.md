 Intelligent Surveillance

A Django-based web application developed as part of my B.Tech academic project. The application provides a platform for users to share ideas while automatically screening user-generated content for abusive language, bullying emojis, and suspicious phishing links before publication.

I am currently improving and studying this project to strengthen my understanding of Django, Python, and web application development.

---
 Features

- User registration and authentication
- Admin approval for newly registered users
- Idea and post sharing with images
- Comment system
- Private chat between users
- Automated content moderation
  - Bad word detection
  - Bullying emoji detection
  - Phishing URL detection
- Detection logging for administrator review
- Feedback management system
- Admin dashboard for user and content management

---
  Technologies Used

- Python
- Django
- HTML
- CSS
- JavaScript
- SQLite
- NLTK
- jQuery

---
 Project Structure

```text
intelligentSurveillance/
│
├── manage.py
├── bad_word_detector.py
├── train_chatbot.py
├── datasets/
├── intelligentSurveillance/
├── isApp/
├── templates/
├── static/
├── db.sqlite3
└── requirements file
```

---
 Getting Started

### Clone the repository

```bash
git clone https://github.com/SameesaFarhath/intelligentSurveillance.git
```

### Move into the project folder

```bash
cd intelligentSurveillance
```

### Install dependencies

```bash
pip install -r reqtt.txt
```

### Apply migrations

```bash
python manage.py migrate
```

### Run the server

```bash
python manage.py runserver
```

Visit:

```
http://127.0.0.1:8000/
```

---

## Learning Objectives

Through this project, I am learning:

- Django Framework
- Python Backend Development
- HTML, CSS and JavaScript
- Git and GitHub
- Database Management
- Web Application Development

---

## Author

**Sameesa Farhath**

- B.Tech in Computer Science and Engineering (Cyber Security)
- Aspiring Software Developer
- GitHub: https://github.com/SameesaFarhath

---

## Disclaimer

This project was developed as part of my academic learning. I am continuously improving my understanding of the codebase and enhancing the project while learning modern software development practices.
