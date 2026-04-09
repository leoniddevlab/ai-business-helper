import streamlit as st
import httpx
import asyncio
import os
from dotenv import load_dotenv

load_dotenv()

# Настройки интерфейса (Пункт 4 ТЗ)
st.set_page_config(page_title="Business AI Assistant", layout="centered")

# Данные для OpenRouter
API_KEY = os.getenv("OPENROUTER_API_KEY")
API_URL = "https://openrouter.ai/api/v1/chat/completions"

async def call_ai(text, mode):
    headers = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}
    data = {
        "model": "google/gemini-2.0-flash-001",
        "messages": [
            {"role": "system", "content": "Ты бизнес-помощник по маркетплейсам Казахстана."},
            {"role": "user", "content": f"Режим: {mode}\nТекст: {text}"}
        ]
    }
    async with httpx.AsyncClient() as client:
        try:
            r = await client.post(API_URL, headers=headers, json=data, timeout=30.0)
            return r.json()['choices'][0]['message']['content']
        except Exception as e:
            return f"Ошибка: {str(e)}"

# Интерфейс (Пункт 4 ТЗ)
st.title("🚀 AI Ассистент: Kaspi & WB")

# Боковое меню (Sidebar)
st.sidebar.header("Меню")
mode = st.sidebar.selectbox("Выберите задачу", ["Ответ клиенту", "Анализ отзыва", "Генерация идеи"])

# Поле ввода
user_input = st.text_area("Введите данные для обработки:")

# Кнопка и результат
if st.button("Запустить обработку"):
    if user_input and API_KEY:
        with st.spinner("Думаю..."):
            res = asyncio.run(call_ai(user_input, mode))
            st.subheader("Результат:")
            st.write(res)
    else:
        st.error("Проверь ввод текста и API ключ в .env!")
