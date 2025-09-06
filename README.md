# 🚀 ARP IVT Project Repository

> **Author:** Liubimov Kirill  
> **Group:** IA-331

---

## 📚 Описание

Этот репозиторий содержит проекты и задания по дисциплине **АРП** (Автоматизация Рабочих Процессов) для группы **ИА-331**.

---

## 🗂️ Структура проекта

- `server.py` — сервер на Python
- `dockerfile` — конфигурация Docker образа
- `README.md` — описание проекта

---

## ⚡ Быстрый старт

1. **Клонируйте репозиторий:**
   ```sh
   git clone https://github.com/yourusername/arp_ivt.git
   ```
2. **Перейдите в папку проекта:**
   ```sh
   cd arp_ivt
   ```
3. **Запустите проект:**
   ```sh
   docker build -t flask-server . # Сборка образа

   docker run -d -p 8080:8000 --name server flask-server # Запуск контейнера с пробросом порта

   docker ps  # находит ID контейнера
   docker stop <container_id> # остановка контейнера
   
   docker rm <container_id> # Удаление контейнера
   docker rmi flask-server # Удаление образа
   ```

---

## 🛠️ Используемые технологии

- Python / Flask
- VS Code
- Git

---

## 📞 Контакты

- Email: llyryk934@gmail.com
- Telegram: [@watashia12](https://t.me/watashia12)

---

> _Успехов в изучении и разработке!_