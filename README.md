**Quick Start**

- **Backend**: Run from `backend` using a Python venv and uvicorn.
- **Frontend**: Run from `frontend` using `npm install` + `npm run dev`.

**Prerequisites**

- Python 3.11+ (or system default that works with requirements)
- Node 18+ and npm

**Backend — Setup & Run (Windows PowerShell)**

1. Open terminal in project root and go to `backend`:

   ```powershell
   cd ai-quiz-generator\backend
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   Copy-Item .env.example .env
   # Edit `backend\.env` and set `GOOGLE_API_KEY` (and `DATABASE_URL` if desired)
   ```

2. Start the server (no autoreload for more stable behavior):

   ```powershell
   python -m uvicorn main:app --host 127.0.0.1 --port 8000 --log-level info
   ```

3. Verify the API:

   ```powershell
   curl -i http://127.0.0.1:8000/
   curl -i -X OPTIONS http://127.0.0.1:8000/generate_quiz -H "Origin: http://localhost:5173" -H "Access-Control-Request-Method: POST"
   ```

Notes:
- If you prefer autoreload during development, use `--reload --reload-dir .` to avoid watching your venv site-packages which can trigger reload loops.
- If the server starts and then immediately exits, check antivirus/Windows Defender or Event Viewer for entries that might terminate python processes.

**Frontend — Setup & Run**

1. From project root:

   ```powershell
   cd ai-quiz-generator\frontend
   npm install
   npm run dev
   ```

2. Open the dev URL shown by Vite (usually `http://localhost:5173`) and use the UI.

**Testing the App**

- Generate a quiz (example — the app expects a Wikipedia article URL):

  ```powershell
  curl -X POST "http://localhost:8000/generate_quiz" -H "Content-Type: application/json" -d '{"url":"https://en.wikipedia.org/wiki/Artificial_intelligence"}'
  ```

- Check history:

  ```powershell
  curl -i http://localhost:8000/history
  ```

**Common Troubleshooting**

- ERR_CONNECTION_REFUSED: the backend is not running or port blocked. Run `netstat -ano | findstr :8000` and ensure uvicorn is running.
- CORS errors: the backend must return `Access-Control-Allow-Origin`. The project sets CORS middleware in `backend/main.py`. Ensure the server is running and your frontend origin (including port) is allowed.
- Backend starts then exits: try running without `--reload`, check Windows Event Viewer and temporarily disable antivirus to see if a policy is killing Python processes. Also try binding to a different port (`--port 9000`) as a test.

**Useful Files**

- Backend entry: `backend/main.py`
- Backend `.env` template: `backend/.env.example`
- Frontend API service: `frontend/src/services/api.js`

If you want, I can add a single PowerShell script to start both backend and frontend together, or add a `Makefile` / `package.json` script to simplify this. Which would you prefer?
# 🎓 AI Wiki Quiz Generator

A full-stack application that generates intelligent quizzes from Wikipedia articles using Google's Gemini AI.

## 🚀 Features

- **Smart Quiz Generation**: Automatically creates 5-10 multiple-choice questions from Wikipedia articles
- **AI-Powered**: Uses Google Gemini 2.5 Flash via LangChain for intelligent content analysis
- **Beautiful UI**: Professional React interface with Tailwind CSS
- **Quiz History**: Save and review all generated quizzes
- **Key Entities Extraction**: Identifies important concepts from articles
- **Summary Generation**: Creates concise summaries of article content

## 🛠 Tech Stack

### Backend
- **Python 3.10+**
- **FastAPI** - High-performance API framework
- **SQLAlchemy** - Database ORM
- **BeautifulSoup4** - Web scraping
- **LangChain** - LLM orchestration
- **Google Gemini API** - AI text generation

### Frontend
- **React** - UI framework
- **Vite** - Build tool
- **Tailwind CSS** - Styling
- **Axios** - HTTP client

## 📁 Project Structure

```
ai-quiz-generator/
├── backend/
│   ├── database.py           # Database configuration
│   ├── models.py             # SQLAlchemy & Pydantic models
│   ├── scraper.py            # Wikipedia scraper
│   ├── llm_quiz_generator.py # Gemini quiz generator
│   ├── main.py               # FastAPI application
│   ├── requirements.txt      # Python dependencies
│   └── .env                  # Environment variables
├── frontend/
│   ├── src/
│   │   ├── components/       # Reusable React components
│   │   ├── tabs/             # Tab components
│   │   ├── services/         # API service
│   │   ├── App.jsx           # Main app component
│   │   └── index.css         # Global styles
│   ├── package.json          # Node dependencies
│   └── ...config files
└── README.md
```

## 🔧 Installation & Setup

### Prerequisites
- Python 3.10+
- Node.js 18+
- Google Gemini API Key ([Get it here](https://makersuite.google.com/app/apikey))

### Backend Setup

1. **Navigate to backend directory**
```bash
cd backend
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

4. **Configure environment variables**
```bash
cp .env.example .env
```

Edit `.env` and add your Gemini API key:
```
GOOGLE_API_KEY=your_api_key_here
DATABASE_URL=sqlite:///./quiz_generator.db
```

5. **Run the backend**
```bash
python main.py
```

Backend will run on `http://localhost:8000`

### Frontend Setup

1. **Navigate to frontend directory**
```bash
cd frontend
```

2. **Install dependencies**
```bash
npm install
```

3. **Run the development server**
```bash
npm run dev
```

Frontend will run on `http://localhost:5173`

## 🎮 Usage

1. **Generate Quiz**
   - Navigate to "Generate Quiz" tab
   - Enter a Wikipedia URL (e.g., `https://en.wikipedia.org/wiki/Tiger`)
   - Click "Generate Quiz"
   - Wait for AI to analyze and generate quiz
   - View questions, answers, summary, and key entities

2. **View History**
   - Navigate to "History" tab
   - See all previously generated quizzes
   - Click "View" to open quiz in modal
   - Refresh to update list

## 📡 API Endpoints

### `POST /generate_quiz`
Generate quiz from Wikipedia URL

**Request:**
```json
{
  "url": "https://en.wikipedia.org/wiki/Tiger"
}
```

**Response:**
```json
{
  "id": 1,
  "url": "https://en.wikipedia.org/wiki/Tiger",
  "title": "Tiger",
  "summary": "The tiger is the largest living cat species...",
  "key_entities": ["Tiger", "Asia", "Bengal tiger", "Siberian tiger"],
  "questions": [
    {
      "question": "What is the largest living cat species?",
      "options": ["Lion", "Tiger", "Leopard", "Jaguar"],
      "answer": "Tiger"
    }
  ],
  "date_generated": "2024-01-15T10:30:00"
}
```

### `GET /history`
Get all quiz history

**Response:**
```json
[
  {
    "id": 1,
    "url": "https://en.wikipedia.org/wiki/Tiger",
    "title": "Tiger",
    "date_generated": "2024-01-15T10:30:00"
  }
]
```

### `GET /quiz/{id}`
Get specific quiz by ID

**Response:** Same as `/generate_quiz`

## 🎨 UI Screenshots

### Generate Quiz Tab
- Clean input form with Wikipedia URL field
- Loading spinner during generation
- Beautiful quiz display with color-coded answers

### History Tab
- Professional table layout
- Modal view for quiz details
- Responsive design

## 🔒 Security Notes

- Never commit `.env` file with API keys
- Use environment variables for sensitive data
- Implement rate limiting for production
- Add authentication for multi-user scenarios

## 🚀 Production Deployment

### Backend
```bash
# Install production server
pip install gunicorn

# Run with gunicorn
gunicorn main:app --workers 4 --worker-class uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

### Frontend
```bash
# Build for production
npm run build

# Preview production build
npm run preview
```

## 🐛 Troubleshooting

### Common Issues

1. **"GOOGLE_API_KEY not found"**
   - Ensure `.env` file exists in backend directory
   - Check API key is correctly set

2. **CORS errors**
   - Verify frontend URL in backend CORS settings
   - Check both servers are running

3. **Quiz generation fails**
   - Verify Wikipedia URL is valid
   - Check Gemini API quota
   - Review backend logs

## 📝 License

MIT License - feel free to use this project for learning and development!

## 🤝 Contributing

Contributions welcome! Please follow these steps:
1. Fork the repository
2. Create feature branch
3. Commit changes
4. Push to branch
5. Open pull request

## 👨‍💻 Author

Built with ❤️ using FastAPI, React, and Gemini AI

---

**Happy Quiz Generating! 🎉**
# AI-Wikipedia-Quiz-Generator
