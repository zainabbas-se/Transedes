# 🔤 Transedes – AI-Powered Translation App

**Transedes** is a lightweight, offline-friendly translation web app built with **Streamlit** and powered by **LibreTranslate**.  
It allows users to translate text between multiple languages such as **English, Urdu, Arabic, Turkish, Chinese, French, German, and Spanish** — all while keeping data private and local.

---

## 🚀 Features

- 🌍 **Translate between 8+ languages** (English, Urdu, Arabic, Turkish, Chinese, French, German, Spanish)
- ⚡ **Fast and simple interface** built with Streamlit
- 🧠 **Offline/local translation support** via Dockerized LibreTranslate
- 🛡️ **Secure API key handling** using `.env` file
- 🔄 Persistent session state (keeps translated text until reset)
- 🧰 Easy to extend — add more languages or features anytime

---

## 🧩 Project Structure
Transedes/
│
├── app.py                 # Streamlit frontend
├── translator.py          # Translation logic using LibreTranslate API
├── .env                   # Stores API URL and key
├── .gitignore             # Ignores .env and cache files
└── requirements.txt       # Python dependencies


---

## ⚙️ Requirements

- **Python 3.9+**
- **Docker** (for local LibreTranslate server)
- Internet (only once for downloading language models)

---

## 📦 Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/transedes.git
cd transedes
```

### 2️⃣ Create and Activate Virtual Environment

```bash
python -m venv .venv
# Windows
.\.venv\Scripts\activate
# Linux/Mac
source .venv/bin/activate
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Run LibreTranslate Locally

Pull and run the LibreTranslate Docker image with your selected languages:

```bash
docker run -it -p 5000:5000 libretranslate/libretranslate --load-only en,ur,ar,tr,zh,fr,de,es
```

📝 This command loads only the listed languages to save time and disk space.

### 5️⃣ Set Environment Variables

Create a `.env` file in the project root:

```bash
TRANSLATION_API_URL=http://localhost:5000/translate
TRANSLATION_API_KEY=
```

---

## ▶️ Running the App

Once LibreTranslate is running and `.env` is configured, start your app:

```bash
streamlit run app.py
```

Then open your browser and go to:
👉 http://localhost:8501

---

## 💡 How It Works

1. **User Input** – You type or paste text in your selected source language.
2. **API Request** – Streamlit sends the text to the LibreTranslate API endpoint.
3. **Translation** – The LLM-based engine translates text into the target language.
4. **Result Display** – The translated text is shown instantly in the second text box.

---

## 🌐 Supported Languages

| Code | Language |
|------|----------|
| en   | English  |
| ur   | Urdu     |
| ar   | Arabic   |
| tr   | Turkish  |
| zh   | Chinese  |
| fr   | French   |
| de   | German   |
| es   | Spanish  |

You can easily add more languages by editing the languages dictionary in `app.py`.

---

## 🛠️ Example Output

| Input (English)          | Output (Urdu)              |
|--------------------------|----------------------------|
| Hello, how are you?      | ہیلو، آپ کیسے ہیں؟          |

---

## 🔐 Environment & Security

- All credentials are stored in `.env` and ignored by Git via `.gitignore`.
- No external API calls if you use a local LibreTranslate server.
- Works entirely offline after models are downloaded.

---

## 🧑‍💻 Author

**Zain Abbas**

- 💼 [LinkedIn](https://linkedin.com/in/your-profile)
- 🧠 [GitHub](https://github.com/your-username)
- ✉️ Email: zain002.sdk@gmail.com

If you like this project, ⭐ star the repo and share feedback!

---

## 🧱 Tech Stack

- **Frontend**: Streamlit
- **Backend**: LibreTranslate (Dockerized API)
- **Language**: Python
- **Env Management**: python-dotenv

---

## 🏁 Example Commands

Start everything in one go:

```bash
docker run -it -p 5000:5000 libretranslate/libretranslate --load-only en,ur,ar,tr,zh,fr,de,es
streamlit run app.py
```

Then open:
👉 http://localhost:8501