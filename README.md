# 🍽️ Restaurant Name Generator

Generate fancy restaurant names and AI-created menu suggestions using **LangChain + Groq LLaMA-3 + Streamlit**.

---

## 🚀 Features
✔️ Select cuisine type (Indian / Italian / Mexican / Arabic / American)  
✔️ AI generates a creative restaurant name  
✔️ AI suggests 8 realistic menu items  
✔️ Clean modern Streamlit UI  
✔️ Fast responses powered by Groq LLaMA-3  
✔️ Works locally  

---

## 🛠️ Tech Stack
- Python  
- Streamlit  
- LangChain  
- Groq (llama-3.1-8b-instant)  
- dotenv  

---

## 📦 Installation

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/your-username/restaurant-name-generator.git
cd restaurant-name-generator
```

### 2️⃣ Create Virtual Environment (Recommended)
```bash
python -m venv myenv
```

Windows:
```bash
myenv\Scripts\activate
```

Mac/Linux:
```bash
source myenv/bin/activate
```

---

## 3️⃣ Install Dependencies

Create `requirements.txt` (if not already present):

```
openai
langchain
langchain==0.0.349
streamlit
python-dotenv
langchain-groq
```

Then install:

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in project root:
```
GROQ_API_KEY=your_groq_api_key_here
```

Get your API key from:
👉 https://console.groq.com/

---

## ▶️ Run the Application

Start Streamlit app:

```bash
streamlit run main.py
```

The app will open automatically in your browser:
```
http://localhost:8501
```

---

## 🧠 How It Works
1️⃣ User selects cuisine  
2️⃣ LangChain prompt asks Groq LLM for a restaurant name  
3️⃣ LangChain generates menu suggestions  
4️⃣ Streamlit displays the result beautifully  

---

## 🖼️ UI Preview
(Add your screenshot here)

![App Screenshot](screenshot.png)

---

## 📝 Project Structure
```
RestaurantNameGenerator
│
├── main.py
├── langchain_helper.py
├── .env
├── requirements.txt
└── README.md
```

---

## 💡 Future Enhancements
- Multiple restaurant name options  
- Download menu as PDF  
- Category-wise menu (Starters / Main / Desserts)  
- Save history  
- Deploy to cloud  

---

## ❤️ Credits
Developed using:
- Groq LLaMA-3  
- LangChain  
- Streamlit  
