# Sujal Mohanty - Portfolio Dashboard

A modern, colorful, and "unscrollable" dashboard-style portfolio website built with Flask, HTML, and CSS. Features an AI-powered chatbot contextually trained on Sujal's resume data using the Groq API.

## Features
- **Modern Dashboard UI**: Sleek, single-screen layout with glassmorphism and neon borders.
- **AI Chatbot助理**: Integrated AI assistant that can answer questions about the portfolio owner.
- **Responsive Navigation**: Smooth transitions between resume sections (Summary, Skills, Experience, Projects, etc.).
- **Flask Backend**: Dynamic content management and AI integration.

## Local Setup
1. Clone the repository:
   ```bash
   git clone <your-repo-url>
   cd <repo-dir>
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Set up environment variables:
   Create a `.env` file from `.env.example` and add your `GROQ_API_KEY`.
4. Run the app:
   ```bash
   python app.py
   ```

## Deployment on Render
1. Connect your GitHub repository to Render.
2. Choose **Web Service**.
3. Set the Environment Variables:
   - `GROQ_API_KEY`: Your Groq API key.
   - `FLASK_ENV`: `production`
4. Deploy!
