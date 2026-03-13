# AI Wikipedia Quiz Generator - Frontend

React + Vite + Tailwind CSS frontend for the AI Wikipedia Quiz Generator.

## Features
- Search Wikipedia articles and generate quizzes using LLM backend
- Interactive quiz display with multiple choice questions
- Quiz history tracking and management
- Responsive tabbed interface (Generate Quiz, History)

## Tech Stack
- React 18
- Vite (build tool)
- Tailwind CSS (styling)
- Axios (API calls)

## Prerequisites
- Node.js 18+
- Backend server running at `http://localhost:8000` (FastAPI Python service)

## Setup & Run

1. Clone the repo:
   
```
   git clone https://github.com/Deepika-R-hub/AI-Wikipedia-Quiz-Generator-frontend.git
   cd AI-Wikipedia-Quiz-Generator-frontend
   
```

2. Install dependencies:
   
```
   npm install
   
```

3. Start development server:
   
```
   npm run dev
   
```

4. Open http://localhost:5173 in browser.

## Build for Production
```
npm run build
```

## Backend Integration
The frontend proxies API calls to `http://localhost:8000`. Ensure the backend is running with endpoints:
- `/generate-quiz`
- `/history`
- etc.

## Project Structure
```
src/
├── components/     # Reusable UI components
├── services/       # API service layer
├── tabs/           # Tab content components
├── App.jsx         # Main app
└── main.jsx        # Entry point
```

See [backend repo](https://github.com/Deepika-R-hub/AI-Wikipedia-Quiz-Generator-backend) for server implementation.
