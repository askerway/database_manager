

import sqlite3
import sys

class TodoManager:
    def __init__(self, db_name="tasks.db"):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self.create_table()

    def create_table(self):
        query = """
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            status TEXT DEFAULT 'Pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        """
        self.cursor.execute(query)
        self.conn.commit()

    def add_task(self, title):
        self.cursor.execute("INSERT INTO tasks (title) VALUES (?)", (title,))
        self.conn.commit()
        print(f"[+] Task added: '{title}'")

    def list_tasks(self):
        self.cursor.execute("SELECT id, title, status, created_at FROM tasks")
        tasks = self.cursor.fetchall()
        
        print(f"\n{'ID':<5} {'STATUS':<10} {'TITLE'}")
        print("-" * 40)
        if not tasks:
            print("No tasks found.")
        for task in tasks:
            # task = (id, title, status, timestamp)
            print(f"{task[0]:<5} {task[2]:<10} {task[1]}")
        print("-" * 40)

    def complete_task(self, task_id):
        self.cursor.execute("UPDATE tasks SET status = 'Done' WHERE id = ?", (task_id,))
        if self.cursor.rowcount > 0:
            self.conn.commit()
            print(f"[+] Task {task_id} marked as Done.")
        else:
            print(f"[!] Task {task_id} not found.")

    def close(self):
        self.conn.close()

def main():
    app = TodoManager()

    # Демонстрация работы (в реальности можно обернуть в input loop)
    print("--- SQLite Python Demo ---")
    
    # Добавляем задачи
    app.add_task("Learn Python SQLite")
    app.add_task("Write a new project")
    app.add_task("Refactor code")

    # Смотрим список
    app.list_tasks()

    # Завершаем задачу №1
    app.complete_task(1)

    # Смотрим обновленный список
    app.list_tasks()

    app.close()

if __name__ == "__main__":
    main()
