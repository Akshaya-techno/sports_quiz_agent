# 🏆 AI-Powered Sports Quiz Generation Agent

## 📌 Project Overview

This project is an AI-powered Sports Quiz Generator that creates engaging multiple-choice quizzes for various sports.

The application uses Retrieval-Augmented Generation (RAG), ChromaDB Vector Database, Wikipedia knowledge retrieval, and the Groq Llama 3.3 language model to generate accurate and interactive quiz questions.

Users can choose a sport and difficulty level, and the application generates five unique multiple-choice questions with correct answers and explanations.

## ✨ Features

- Select different sports
- Choose difficulty level (Easy, Medium, Hard)
- Generates 5 multiple-choice quiz questions
- Provides four answer options
- Displays correct answer
- Includes short explanation
- Uses Retrieval-Augmented Generation (RAG)
- Stores knowledge in ChromaDB
- Retrieves sports information from Wikipedia
- Uses Groq Llama 3.3 for quiz generation

## 🛠 Technologies Used

- Python 3.11
- Streamlit
- Groq API
- Llama 3.3 70B Versatile
- ChromaDB
- Wikipedia API
- Sentence Transformers
- python-dotenv

## 📁 Project Structure

```text
sports-quiz-agent/
│
├── app.py
├── config.py
├── quiz_generator.py
├── rag.py
├── vector_store.py
├── web_search.py
├── requirements.txt
├── .env
├── README.md
└── chroma_db/
```

## ⚙ Installation

Clone the repository.

```bash
git clone <repository-url>
```

Move into the project folder.

```bash
cd sports-quiz-agent
```

Create a virtual environment.

```bash
python -m venv ai-env
```

Activate it.

### Windows

```bash
.\ai-env\Scripts\Activate.ps1
```

Install dependencies.

```bash
pip install -r requirements.txt
```

## 🔑 Environment Variables

Create a `.env` file in the project root.

```env
GROQ_API_KEY=your_api_key_here
```

## ▶ Running the Application

Start the Streamlit application.

```bash
streamlit run app.py
```

The application will open in your browser.

## 🔄 How It Works

1. User selects a sport.
2. User selects the difficulty level.
3. Sports information is retrieved from Wikipedia.
4. Retrieved content is stored in ChromaDB.
5. Relevant information is retrieved from the vector database.
6. Retrieved context is sent to the Groq Llama 3.3 model.
7. The AI generates five fact-based quiz questions.
8. Streamlit displays the quiz with answers and explanations.

## 🏗 System Architecture

```text
User
   │
   ▼
Streamlit UI
   │
   ▼
Wikipedia Search
   │
   ▼
ChromaDB Vector Database
   │
Retrieve Relevant Context
   │
   ▼
Groq Llama 3.3
   │
Generate Quiz
   │
   ▼
Display Quiz
```

## 🚀 Future Enhancements

- Add live sports news retrieval
- Support additional sports
- Add quiz score tracking
- Export quizzes to PDF
- Add user authentication
- Improve vector search with richer sports datasets

## 👨‍💻 Author

**Akshaya C**

Aspiring Software Engineer | Java Backend Developer | AI Enthusiast
