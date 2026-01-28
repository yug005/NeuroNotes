# 🧠 NeuroNotes

<div align="center">
  <img src="https://img.shields.io/badge/Python-3.8+-blue.svg" alt="Python Version">
  <img src="https://img.shields.io/badge/Flask-2.3+-green.svg" alt="Flask Version">
  <img src="https://img.shields.io/badge/SQLite-3.0+-orange.svg" alt="SQLite Version">
  <img src="https://img.shields.io/badge/Bootstrap-5.3+-purple.svg" alt="Bootstrap Version">
  <br>
  <img src="https://img.shields.io/badge/License-MIT-yellow.svg" alt="License">
  <img src="https://img.shields.io/badge/PRs-Welcome-brightgreen.svg" alt="PRs Welcome">
</div>

---

## ✨ Overview

**NeuroNotes** is a cutting-edge note-taking and task management application that combines heuristic-based note summarization logic with a sleek, modern interface. Built with Flask and enhanced by intelligent text analysis algorithms, it helps users organize their thoughts, generate actionable tasks from notes, and maintain productivity with style.

<div align="center">
  <img src="https://via.placeholder.com/800x400/667eea/ffffff?text=NeuroNotes+Dashboard" alt="NeuroNotes Dashboard" width="80%">
</div>

---

## 🚀 Features

### 🎯 Core Functionality
- **🔐 Secure Authentication**: JWT-based user registration and login system
- **📝 Smart Note Management**: Create, view, and organize notes with AI-powered summaries
- **✅ Task Generation**: Automatically generate tasks from your notes using AI
- **🎨 Modern UI**: Beautiful gradient design with smooth animations and responsive layout
- **📱 Mobile-Friendly**: Fully responsive design that works on all devices

### 🤖 AI-Powered Features
- **🧠 Intelligent Summarization**: Heuristic-based text analysis for note summaries
- **🎯 Task Extraction**: AI-driven task generation from note content
- **⚡ Real-time Processing**: Instant AI responses with loading indicators

### 🎨 User Experience
- **🌈 Gradient Design**: Stunning purple-to-blue gradient background
- **✨ Smooth Animations**: Hover effects and transitions throughout the interface
- **🎭 Font Awesome Icons**: Professional iconography for enhanced visual appeal
- **💫 Glass-morphism**: Modern semi-transparent container design

---

## 🛠️ Tech Stack

### Backend
- **🐍 Python 3.8+**: Core programming language
- **🌶️ Flask**: Lightweight web framework
- **🗄️ SQLAlchemy**: ORM for database operations
- **💾 SQLite**: Lightweight database solution
- **🔑 Flask-JWT-Extended**: JWT authentication
- **🤖 Custom AI Engine**: Heuristic text summarization

### Frontend
- **🎨 HTML5/CSS3**: Modern markup and styling
- **⚛️ Bootstrap 5.3**: Responsive framework
- **🎯 Font Awesome 6**: Icon library
- **📜 Vanilla JavaScript**: Client-side interactions
- **🎭 Local Storage**: Token persistence

---

## 📦 Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Quick Start

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/neuro-notes.git
   cd neuro-notes
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Open your browser**
   ```
   http://localhost:5000
   ```

---

## 🎮 Usage

### Getting Started
1. **Register**: Create a new account with username and password
2. **Login**: Authenticate to access your personal dashboard
3. **Create Notes**: Write your thoughts and ideas
4. **Generate Summaries**: Click "AI Summary" for intelligent insights
5. **Create Tasks**: Add manual tasks or generate them from notes
6. **Mark Complete**: Track your progress with task completion

### AI Features
- **Smart Summaries**: Get concise overviews of your notes
- **Task Generation**: Automatically extract actionable items from your content
- **Real-time Feedback**: Visual loading states during AI processing

---

## 📡 API Endpoints

### Authentication
```
POST /auth/register    # User registration
POST /auth/login       # User login
```

### Notes Management
```
GET    /notes/              # List all user notes
POST   /notes/              # Create new note
GET    /notes/{id}/summary  # Get AI summary for note
POST   /notes/{id}/generate-tasks  # Generate tasks from note
```

### Tasks Management
```
GET    /tasks/         # List all user tasks
POST   /tasks/         # Create new task
PATCH  /tasks/{id}     # Update task (mark complete)
```

### Health Check
```
GET /health           # Application health status
```

---

## 🏗️ Project Structure

```
neuro-notes/
├── app.py                 # Main Flask application
├── database.py           # Database configuration
├── models.py             # SQLAlchemy models
├── auth.py               # Authentication blueprint
├── notes.py              # Notes management blueprint
├── tasks.py              # Tasks management blueprint
├── ai.py                 # AI summarization engine
├── requirements.txt      # Python dependencies
├── static/
│   └── index.html        # Frontend application
├── instance/             # SQLite database location
├── __pycache__/          # Python cache files
└── README.md            # Project documentation
```

---

## 🎨 Screenshots

<div align="center">
  <h3>🔐 Authentication Page</h3>
  <img src="https://via.placeholder.com/600x400/667eea/ffffff?text=Login+Page" alt="Login Page" width="70%">

  <h3>📝 Notes Dashboard</h3>
  <img src="https://via.placeholder.com/600x400/764ba2/ffffff?text=Notes+Dashboard" alt="Notes Dashboard" width="70%">

  <h3>✅ Tasks Management</h3>
  <img src="https://via.placeholder.com/600x400/667eea/ffffff?text=Tasks+Management" alt="Tasks Management" width="70%">
</div>

---

## 🤝 Contributing

We welcome contributions! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Development Guidelines
- Follow PEP 8 style guidelines
- Write clear, concise commit messages
- Add tests for new features
- Update documentation as needed

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- **Flask** for the amazing web framework
- **Bootstrap** for the responsive design system
- **Font Awesome** for the beautiful icons
- **SQLAlchemy** for the powerful ORM
- **JWT** for secure authentication

---

## 📞 Support

If you have any questions or need help:

- 📧 Email: support@neurontes.com
- 🐛 Issues: [GitHub Issues](https://github.com/yourusername/neuro-notes/issues)
- 📖 Docs: [Documentation](https://github.com/yourusername/neuro-notes/wiki)

---

<div align="center">
  <h3>⭐ Star this repo if you found it helpful!</h3>
  <p>Made with ❤️ and lots of ☕</p>
</div></content>
<parameter name="filePath">d:/NeuroNotes/README.md