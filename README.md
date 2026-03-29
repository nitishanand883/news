# 📰 NewsHub - News Aggregator App

A modern, responsive news aggregator application that fetches and displays news from multiple sources with advanced filtering capabilities.

## 📋 Table of Contents

- [Features](#features)
- [Tech Stack](#tech-stack)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Running the Application](#running-the-application)
- [API Endpoints](#api-endpoints)
- [Project Structure](#project-structure)
- [Contributing](#contributing)
- [License](#license)

## ✨ Features

- **Multi-Source News Aggregation**: Combines news from NewsAPI and GNews
- **Advanced Filtering**: Filter by topic, keyword, country, and language
- **Modern UI**: Beautiful, responsive design with glassmorphism effects
- **Real-time Search**: Instant search with loading states
- **Cross-Platform**: Works on desktop and mobile devices
- **FastAPI Backend**: High-performance Python backend
- **React Frontend**: Modern React application with hooks

## 🛠 Tech Stack

### Backend
- **Python 3.12**
- **FastAPI** - Modern, fast web framework
- **Uvicorn** - ASGI server
- **Requests** - HTTP library
- **python-dotenv** - Environment variable management

### Frontend
- **React 19** - UI library
- **React DOM** - React rendering
- **CSS3** - Modern styling with gradients and animations
- **Create React App** - Build setup

### APIs
- **NewsAPI** - Comprehensive news data
- **GNews** - Alternative news source

## 📋 Prerequisites

Before running this application, make sure you have the following installed:

- **Python 3.12** or higher
- **Node.js 16** or higher
- **npm** or **yarn**
- **Git**

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd news
```

### 2. Backend Setup

```bash
# Create virtual environment
python -m venv myenv

# Activate virtual environment
# On Windows:
myenv\Scripts\activate
# On macOS/Linux:
source myenv/bin/activate

# Install Python dependencies
pip install -r requirements.txt
```

### 3. Frontend Setup

```bash
# Navigate to frontend directory
cd frontend

# Install Node.js dependencies
npm install

# Go back to root directory
cd ..
```

## ⚙️ Configuration

### Environment Variables

Create a `.env` file in the root directory:

```env
NEWS_API_KEY=your_newsapi_key_here
GNEWS_API_KEY=your_gnews_api_key_here
```

### Getting API Keys

1. **NewsAPI**: Sign up at [newsapi.org](https://newsapi.org) and get your API key
2. **GNews**: Sign up at [gnews.io](https://gnews.io) and get your API key

## 🏃 Running the Application

### Development Mode

1. **Start the Backend** (Terminal 1):
```bash
# Activate virtual environment
source myenv/bin/activate

# Start FastAPI server
uvicorn main:app --reload
```

2. **Start the Frontend** (Terminal 2):
```bash
cd frontend
npm start
```

3. **Access the Application**:
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - API Documentation: http://localhost:8000/docs

### Production Build

```bash
# Build the frontend
cd frontend
npm run build

# The build files will be in frontend/build/
```

## 📡 API Endpoints

### GET /news

Fetch news articles with optional filtering.

**Parameters:**
- `topic` (string, optional): News category (default: "technology")
- `keyword` (string, optional): Search term in article titles
- `country` (string, optional): 2-letter ISO country code (e.g., "us", "gb")
- `language` (string, optional): 2-letter ISO language code (e.g., "en", "es")

**Example Requests:**
```bash
# Get technology news
GET /news?topic=technology

# Get news from United States
GET /news?topic=technology&country=us

# Get news in Spanish
GET /news?topic=technology&language=es

# Search for specific keyword
GET /news?keyword=artificial%20intelligence
```

**Response:**
```json
{
  "articles": [
    {
      "title": "Article Title",
      "source": "Source Name",
      "url": "https://example.com/article",
      "published": "2024-01-01T12:00:00Z"
    }
  ]
}
```

## 📁 Project Structure

```
news/
├── main.py                    # FastAPI application
├── requirements.txt           # Python dependencies
├── .env                       # Environment variables
├── myenv/                     # Python virtual environment
├── services/
│   ├── aggregator.py          # News aggregation logic
│   ├── newsapi.py            # NewsAPI integration
│   └── gnews.py              # GNews integration
├── utils/
│   └── config.py             # Configuration management
├── frontend/
│   ├── public/
│   │   ├── index.html
│   │   └── manifest.json
│   ├── src/
│   │   ├── App.js           # Main React component
│   │   ├── App.test.js
│   │   ├── index.js
│   │   ├── index.css
│   │   └── setupTests.js
│   ├── package.json
│   └── README.md
└── README.md                 # This file
```

## 🔧 Available Scripts

### Backend Scripts
- `uvicorn main:app --reload` - Start development server
- `uvicorn main:app` - Start production server

### Frontend Scripts
- `npm start` - Start development server
- `npm run build` - Build for production
- `npm test` - Run tests
- `npm run eject` - Eject from Create React App

## 🌍 Supported Countries

The app supports news filtering for the following countries:
- United States (us)
- United Kingdom (gb)
- Canada (ca)
- Australia (au)
- Germany (de)
- France (fr)
- Italy (it)
- Spain (es)
- Netherlands (nl)
- Belgium (be)
- Switzerland (ch)
- Austria (at)
- Portugal (pt)
- Russia (ru)
- Japan (jp)
- China (cn)
- India (in)
- Brazil (br)
- Mexico (mx)
- Argentina (ar)
- South Africa (za)

## 🗣️ Supported Languages

Available language filters:
- English (en)
- Spanish (es)
- French (fr)
- German (de)
- Italian (it)
- Portuguese (pt)
- Russian (ru)
- Arabic (ar)
- Chinese (zh)
- Japanese (ja)
- Korean (ko)
- Hindi (hi)
- Dutch (nl)
- Swedish (sv)
- Norwegian (no)
- Danish (da)
- Finnish (fi)
- Polish (pl)
- Turkish (tr)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 Development Notes

- The backend uses CORS middleware to allow requests from the React frontend
- News articles are deduplicated and sorted by publication date
- The frontend uses modern CSS with backdrop-filter for glassmorphism effects
- API keys are stored securely in environment variables

## 🐛 Troubleshooting

### Common Issues

1. **Port already in use**: Kill processes using ports 3000 or 8000
   ```bash
   lsof -ti:3000 | xargs kill -9
   lsof -ti:8000 | xargs kill -9
   ```

2. **API key errors**: Ensure `.env` file exists with valid API keys

3. **CORS errors**: Make sure both frontend and backend are running

4. **Module not found**: Ensure virtual environment is activated for backend

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

**Happy coding! 🚀**

Built with ❤️ using React, FastAPI, and modern web technologies.</content>
<parameter name="filePath">/home/nitish-anand/python_projects/news/README.md