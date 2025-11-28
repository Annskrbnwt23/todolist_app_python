import mysql.connector

# Koneksi ke database
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="bnwt!@#)(*",
        database="todo_app"
    )

# Fungsi enkripsi & dekripsi XOR
def xor_cipher(text, key):
    return "".join(chr(ord(c) ^ ord(key)) for c in text)

# CREATE
def tambah_task():
    title = input("Masukkan Title: ")
    description = input("Masukkan Description: ")
    status = input("Masukkan Status: ")

    key = "k"
    enc_title = xor_cipher(title, key)
    enc_description = xor_cipher(description, key)
    enc_status = xor_cipher(status, key)

    db = get_connection()
    cursor = db.cursor()

    sql = "INSERT INTO tasks (title, description, status) VALUES (%s, %s, %s)"
    cursor.execute(sql, (enc_title, enc_description, enc_status))
    db.commit()

    print("✓ Task berhasil ditambahkan (terenkripsi)!\n")

# READ
def lihat_task():
    key = "k"

    db = get_connection()
    cursor = db.cursor()
    cursor.execute("SELECT id, title, description, status FROM tasks")
    rows = cursor.fetchall()

    print("\n===== Daftar Task =====")
    for r in rows:
        dec_title = xor_cipher(r[1], key)
        dec_desc = xor_cipher(r[2], key)
        dec_status = xor_cipher(r[3], key)

        print(f"ID: {r[0]}")
        print(f"Title: {dec_title}")
        print(f"Description: {dec_desc}")
        print(f"Status: {dec_status}")
        print("------------------------")
    print("")

# UPDATE
def update_task():
    lihat_task()
    task_id = input("Masukkan ID task yang ingin diupdate: ")

    title = input("Masukkan Title baru: ")
    description = input("Masukkan Description baru: ")
    status = input("Masukkan Status baru: ")

    key = "k"
    enc_title = xor_cipher(title, key)
    enc_description = xor_cipher(description, key)
    enc_status = xor_cipher(status, key)

    db = get_connection()
    cursor = db.cursor()

    sql = """
        UPDATE tasks 
        SET title=%s, description=%s, status=%s
        WHERE id=%s
    """
    cursor.execute(sql, (enc_title, enc_description, enc_status, task_id))
    db.commit()

    print("✓ Task berhasil diperbarui!\n")

# DELETE
def delete_task():
    lihat_task()
    task_id = input("Masukkan ID task yang ingin dihapus: ")

    db = get_connection()
    cursor = db.cursor()

    sql = "DELETE FROM tasks WHERE id=%s"
    cursor.execute(sql, (task_id,))
    db.commit()

    print("✓ Task berhasil dihapus!\n")

# MENU UTAMA
def main():
    while True:
        print("=== TO DO LIST ===")
        print("1. Tambah Task")
        print("2. Lihat Task")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Keluar")

        pilih = input("Pilih Menu: ")

        if pilih == "1":
            tambah_task()
        elif pilih == "2":
            lihat_task()
        elif pilih == "3":
            update_task()
        elif pilih == "4":
            delete_task()
        elif pilih == "5":
            print("Keluar...")
            break
        else:
            print("Pilihan Salah.\n")

# Jalankan program
main()
