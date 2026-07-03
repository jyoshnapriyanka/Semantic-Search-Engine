# 🔍 Semantic Search Engine for Academic Literature Discovery

A web-based Semantic Search Engine that helps users discover relevant academic research papers using Natural Language Processing (NLP) and semantic similarity search. Instead of relying on keyword matching, the application understands the meaning of user queries and retrieves the most relevant research papers using vector embeddings and FAISS.

---

## 📋 Features

✅ Semantic Search using AI embeddings

✅ Fast similarity search powered by FAISS

✅ User Login and Registration

✅ Interactive Web Dashboard

✅ Research Paper Recommendation

✅ Efficient Vector Indexing

✅ Flask-based Web Application

---

## 🛠️ Requirements

### System Requirements

* Python 3.8 or higher

### Python Libraries

```text
Flask
sentence-transformers
faiss-cpu
pandas
numpy
scikit-learn
pickle
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## 🚀 Installation & Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/your-username/Semantic-Search-Engine.git

cd Semantic-Search-Engine
```

### Step 2: Create a Virtual Environment

**Windows**

```bash
python -m venv venv

venv\Scripts\activate
```

**Linux / macOS**

```bash
python -m venv venv

source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the Application

```bash
python app.py
```

Open your browser:

```text
http://127.0.0.1:5000
```

---

## 📦 Project Structure

```text
Semantic-Search-Engine/
│
├── app.py
├── model.py
├── requirements.txt
├── dataset.csv
├── faiss_index.bin
├── papers.pkl
├── users.json
│
├── static/
│   └── style.css
│
├── templates/
│   ├── dashboard.html
│   ├── login.html
│   ├── register.html
│   └── results.html
│
└── README.md
```

---

## 💡 Usage

1. Register or log in.
2. Enter an academic research query.
3. The system converts the query into embeddings.
4. FAISS retrieves the most relevant papers.
5. Browse the recommended research papers.

---

## 🔧 Technologies Used

* Python
* Flask
* Sentence Transformers
* FAISS
* Pandas
* NumPy
* HTML
* CSS

---

## 📈 Future Enhancements

* PDF upload support
* Multiple datasets
* Advanced filters
* User bookmarks
* Cloud deployment
* REST API

---

## 📄 License

This project is for educational purposes.

---

## 👤 Author

**Jyothsna Priyanka Tadiboina**

GitHub: https://github.com/your-github-username

---

## ⭐ Support

If you like this project, please give it a ⭐ on GitHub.
