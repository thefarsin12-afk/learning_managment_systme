# 🚀 LearnX – Learning Management System (LMS)

**LearnX** is a backend-focused Learning Management System developed using Python, Django REST Framework, and MySQL. It provides a structured platform where trainers can manage courses and learning materials, while students can enroll in courses, access learning content, and submit course reviews.

The project is currently under development.

## 🎯 Project Overview

LearnX supports two types of users:

- **Trainer** – Creates and manages courses, modules, and lessons.
- **Student** – Explores available courses, enrolls in courses, accesses learning materials, and submits course reviews.

## 👥 User Roles & Features

### 👨‍🏫 Trainer

- User registration and authentication.
- Manage trainer profiles.
- Create and manage courses.
- Add modules to courses.
- Add lessons to modules.
- Manage course learning content.

### 🎓 Student

- User registration and authentication.
- Manage student profiles.
- Browse available courses.
- Enroll in courses.
- Access enrolled course content.
- View modules and lessons.
- Submit course reviews and ratings.

## 🛠️ Technologies Used

| Technology            | Purpose                     |
| --------------------- | --------------------------- |
| Python                | Backend Programming         |
| Django                | Backend Framework           |
| Django REST Framework | REST API Development        |
| MySQL                 | Database                    |
| REST API              | Client-Server Communication |
| Git & GitHub          | Version Control             |

## 📂 Project Applications

The backend is organized into separate Django applications for better code organization and maintainability.

| Application | Description                                        |
| ----------- | -------------------------------------------------- |
| Account     | User authentication, roles, and profile management |
| Course      | Course creation and management                     |
| Module      | Course module management                           |
| Lesson      | Lesson creation and management                     |
| Enrollment  | Student course enrollment and management           |
| Review      | Course reviews, feedback, and rating management    |

## 🔄 Application Workflow

1. Users register as either a Trainer or Student.
2. Trainers create courses.
3. Trainers add modules to their courses.
4. Trainers add lessons to modules.
5. Students browse available courses.
6. Students enroll in courses.
7. Enrolled students access course modules and lessons.
8. Students submit reviews and ratings for their enrolled courses.

## 📈 Development Progress

- [x] Account Application
- [x] Course Application
- [x] Module Application
- [x] Lesson Application
- [x] Enrollment Application
- [x] Review Application
- [ ] Complete API integration and testing

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/thefarsin12-afk/learning_managment_systme.git
```

### 2. Navigate to the Project Directory

```bash
cd learning_managment_systme
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Database

Configure your MySQL database settings in `settings.py` or your environment configuration.

### 7. Apply Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 8. Run the Development Server

```bash
python manage.py runserver
```

The development server will be available at:

```text
http://127.0.0.1:8000/
```

## 🔗 GitHub Repository

[LearnX – Learning Management System](https://github.com/thefarsin12-afk/learning_managment_systme)

## 🚧 Project Status

**Currently Under Development**

LearnX is an ongoing backend development project. Core applications for accounts, courses, modules, lessons, enrollments, and reviews have been developed. API integration, testing, and further improvements are ongoing.

## 👨‍💻 Developer

**Muhammed Farsin M**

- GitHub: [@thefarsin12-afk](https://github.com/thefarsin12-afk)

---

⭐ If you find this project interesting, feel free to explore the repository!
