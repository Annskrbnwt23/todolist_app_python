<div align="center">
📝 To-Do List CLI — Python & MySQL

Simple CRUD App with XOR Encryption

<img src="https://img.shields.io/badge/Python-3.10+-blue?logo=python"> <img src="https://img.shields.io/badge/MySQL-Database-orange?logo=mysql"> <img src="https://img.shields.io/badge/Status-Active-success"> <br><br>

A command line based To-Do List app built using Python & MySQL
with CRUD functionality + XOR encryption for task data 🔐

</div>
🚀 Fitur

✨ Tambah task baru (Create)
📋 Menampilkan semua task (Read)
✏️ Memperbarui task (Update)
🗑️ Menghapus task (Delete)
🔐 Data task dienkripsi dengan XOR Cipher sebelum disimpan ke database

🧰 Teknologi
Komponen	Teknologi
Bahasa Pemrograman	Python
Database	MySQL
Library	mysql-connector-python
📦 Instalasi, Cara Penggunaan, Enkripsi & Struktur Project
🔹 Instalasi
git clone https://github.com/username/todolist-python.git
cd todolist-python
pip install mysql-connector-python


Buat database bernama todo_app

Import file Dumb20251125.sql

Jika kredensial database berbeda, sesuaikan di app.py:

host="localhost",
user="root",
password="your-password",
database="todo_app"

🔹 Menjalankan Program
python app.py

🔹 Cara Penggunaan

Menu utama yang akan tampil:

=== TO DO LIST ===
1. Tambah Task
2. Lihat Task
3. Update Task
4. Delete Task
5. Keluar

🔹 Tentang Enkripsi

Data title, description, dan status terenkripsi otomatis menggunakan fungsi:

xor_cipher(text, key)

🔹 Struktur Project
📁 todolist-python
│── app.py
│── Dumb20251125.sql
│── README.md

👤 Author

Annisa Sekar Banowati
💌 Project dibuat untuk pembelajaran & pengembangan skill pemrograman

<div align="center"> ⭐ Jika project ini bermanfaat, jangan lupa beri bintang di GitHub ya! ⭐ </div>