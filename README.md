# 🎓 LearnX – Learning Management System (LMS)

**LearnX** is a Learning Management System designed to connect trainers and students through an organized online learning platform.

The platform allows trainers to create and manage courses, modules, tasks, and lessons, while students can enroll in courses and access learning materials.

Currently, the backend development is completed, and frontend development is in progress.

## 🚀 Project Status

- Backend Development: Completed
- Frontend Development: In Progress

## ✨ Key Features

### 👤 User Management
- Custom User Model using Django.
- Two user roles: Trainer and Student.
- Custom Authentication.
- Token Authentication and JWT Authentication.
- Separate Trainer and Student Profiles.
- Automatic Profile Creation using Django Signals.
- Email Sending System.

### 🔐 Authentication & Authorization
- Role-Based Access Control.
- Custom Permissions.
- Protected API Endpoints.
- User Authentication and Authorization.

### 📚 Course Management
- Trainers can create and manage courses.
- Trainers can organize courses into modules.
- Trainers can add lessons and learning materials.
- Students can browse and enroll in courses.
- Enrollment Management.

### 📝 Task & Review Management
- Task Management.
- Review and Feedback System.
- Course Rating and Feedback.

### ⚙️ API Features
- RESTful API Development.
- Django REST Framework Serializers.
- Model Validation.
- Django ORM Queries.
- Generic API Views.
- API Throttling.
- CORS Configuration.

## 🛠️ Technologies Used

| Category | Technologies |
|---|---|
| Backend | Python, Django |
| API Development | Django REST Framework |
| Database | MySQL |
| Authentication | Token Authentication, JWT |
| Frontend | React.js, HTML, CSS, JavaScript |
| API Testing | Postman (Task Module API Testing) |
| Version Control | Git, GitHub |

## 🏗️ Project Architecture

LearnX follows a role-based architecture with two main user types:

**1. Trainer**
- Create and manage courses.
- Add modules to courses.
- Create lessons and tasks.
- Manage course content.

**2. Student**
- Register and log in.
- Browse available courses.
- Enroll in courses.
- Access course modules and lessons.
- Submit reviews and feedback.

## ⚙️ Backend Setup

Follow these steps to run the backend locally.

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

### 4. Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure the Database

Create a MySQL database and configure your database credentials in the Django settings or environment variables.

### 7. Apply Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 8. Run the Development Server

```bash
python manage.py runserver
```

The backend server will be available at:

```text
http://127.0.0.1:8000/
```

## 🔮 Future Improvements

- Complete the React.js frontend.
- Integrate frontend with backend REST APIs.
- Improve the user dashboard.
- Add more learning management features.

## 📌 Learning Outcomes

Through this project, I gained practical experience in:

- Building REST APIs using Django REST Framework.
- Implementing custom user authentication.
- Managing role-based permissions.
- Working with MySQL and Django ORM.
- Using Django Signals for automatic profile creation.
- Implementing email functionality.
- Handling API validation and throttling.
- Managing project development using Git and GitHub.

## 👨‍💻 Developer

**Muhammed Farsin M**

- GitHub: [@thefarsin12-afk](https://github.com/thefarsin12-afk)
- LinkedIn: [Muhammed Farsin](https://www.linkedin.com/in/thefarsii/)

---

⭐ If you find this project interesting, feel free to explore the repository!

**Built with Python, Django REST Framework and MySQL.**
