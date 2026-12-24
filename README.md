# GitScope AI
### AI-Powered GitHub Repository Analysis and Skill Gap Detection

GitScope AI is an intelligent GitHub analysis platform designed to evaluate developers' technical skills based on their GitHub repositories and identify areas for improvement according to their selected career roles.

The platform analyzes repository information, programming languages, project activities, and technical evidence to understand a developer's existing skill set. Based on this analysis, it identifies skill gaps and generates personalized learning priorities and recommendations to help developers improve their technical capabilities.

---

## 🚀 Key Features

### 1. GitHub Repository Analysis
- Fetches GitHub user and repository information.
- Analyzes repository data and programming languages.
- Extracts technical evidence from repositories.
- Evaluates developers' technical skills based on available evidence.

### 2. Role-Based Skill Analysis
- Supports multiple technical career roles.
- Evaluates skills according to the selected career role.
- Identifies relevant technical skills and their coverage.
- Provides role-specific skill analysis.

### 3. Skill Evidence Extraction
- Extracts technical skill evidence from GitHub repositories.
- Identifies programming languages, frameworks, and technologies.
- Evaluates available repository information to determine skill relevance.

### 4. Skill Gap Analysis
- Compares existing technical skills against role-specific requirements.
- Identifies missing and underdeveloped skills.
- Highlights areas that require improvement.

### 5. Learning Priority and Recommendations
- Identifies important skills that developers should improve.
- Generates personalized learning priorities.
- Recommends relevant technologies and learning areas based on identified skill gaps.

---

## 🛠️ Technologies Used

| Component | Technologies |
|---|---|
| Frontend | React.js, JavaScript |
| Frontend Styling | CSS |
| Backend | Python, Flask |
| API Integration | GitHub REST API |
| Data Processing | Python |
| HTTP Requests | Requests |
| Environment Configuration | Python dotenv |
| Development Tools | VS Code, Git, GitHub |

---

## 🏗️ Project Structure

```text
GitScope-AI/
│
├── backend/
│   ├── app.py
│   ├── github_client.py
│   ├── repository_analyzer.py
│   ├── skill_evidence_extractor.py
│   ├── skill_score.py
│   ├── skill_gap_analyzer.py
│   ├── learning_priority.py
│   ├── learning_recommender.py
│   ├── requirements.txt
│   └── .env.example
│
├── github-intelligence-frontend/
│   ├── src/
│   ├── public/
│   ├── package.json
│   └── ...
│
├── screenshots/
│
├── .gitignore
└── README.md
```

*Note: Adjust the listed files to match the actual files in your repository.*

---

## ⚙️ Installation and Setup

### Prerequisites

Make sure you have installed:

- Python 3.11 or later
- Node.js and npm
- Git
- GitHub account

### 1. Clone the Repository

```bash
git clone https://github.com/jayasreegoshika2005/GitScope-AI.git
```

Navigate into the project:

```bash
cd GitScope-AI
```

### 2. Backend Setup

Navigate to the backend directory:

```bash
cd backend
```

Create a virtual environment:

```bash
python3 -m venv venv
```

Activate the environment on macOS/Linux:

```bash
source venv/bin/activate
```

Install the backend dependencies:

```bash
pip install -r requirements.txt
```

### 3. GitHub Token Configuration

Generate a GitHub Personal Access Token from:

https://github.com/settings/personal-access-tokens

Create a `.env` file inside the backend directory:

```env
GITHUB_TOKEN=your_github_personal_access_token
```

**Important:** Never upload your actual `.env` file or GitHub token to GitHub.

### 4. Run the Backend

From the backend directory:

```bash
python app.py
```

The Flask backend runs at:

```text
http://127.0.0.1:5000
```

### 5. Frontend Setup

Open another terminal and navigate to the frontend:

```bash
cd github-intelligence-frontend
```

Install dependencies:

```bash
npm install
```

Start the development server:

```bash
npm run dev
```

Open the local frontend URL displayed in your terminal, usually:

```text
http://localhost:5173
```

---

## 🔍 How GitScope AI Works

1. The user logs into the application.
2. The user enters a GitHub username.
3. The user selects a target technical career role.
4. GitScope AI fetches the user's GitHub profile and repository information.
5. Repository analysis extracts technical skill evidence.
6. The skill evaluation module assesses existing technical skills.
7. The skill gap analyzer compares the identified skills with the selected role requirements.
8. The learning priority module identifies areas requiring improvement.
9. The recommendation module provides relevant learning suggestions.

---

## 🎯 Supported Career Roles

- Software Engineer
- AI/ML Engineer
- Data Scientist
- Data Analyst
- UI/UX Designer

---

## 🔐 Security

- GitHub Personal Access Tokens are stored using environment variables.
- Sensitive configuration files should not be committed to the repository.
- API access should follow GitHub's authentication and rate-limit policies.

---

## 👩‍💻 Developer

**Jayasree Goshika**

GitHub: https://github.com/jayasreegoshika2005

---

## 📌 Future Enhancements

- Improve skill evaluation and evidence accuracy.
- Expand role-specific skill requirements.
- Enhance learning recommendations.
- Add comprehensive testing and performance evaluation.
- Deploy the application for public access.

---

## 📄 License

This project is currently available as a personal development project. A formal open-source license can be added if the project is intended for public reuse.
