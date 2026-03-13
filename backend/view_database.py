"""
Simple SQLite Database Viewer for Quiz Generator
Save as: view_database.py
Run: python view_database.py
"""
import sqlite3
import json
from datetime import datetime

DATABASE_PATH = "quiz_generator.db"

def connect_and_view():
    """Connect to database and display quizzes"""
    try:
        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()

        # Get all quizzes
        cursor.execute("SELECT id, title, url, date_generated, quiz_data FROM quiz_entries ORDER BY date_generated DESC")
        quizzes = cursor.fetchall()

        print("🎓 AI QUIZ GENERATOR - DATABASE VIEWER")
        print("=" * 80)
        print("📚 YOUR QUIZ DATABASE")
        print("=" * 80)

        if not quizzes:
            print("📝 No quizzes found in database.")
            print("💡 Generate some quizzes first!")
            return

        for quiz in quizzes:
            quiz_id, title, url, date_generated, quiz_data = quiz
            quiz_data_parsed = json.loads(quiz_data)

            print(f"\n🆔 ID: {quiz_id}")
            print(f"📝 Title: {title}")
            print(f"🔗 URL: {url}")
            print(f"📅 Date: {date_generated}")
            print(f"❓ Questions: {len(quiz_data_parsed.get('questions', []))}")
            print("-" * 80)

        print(f"\n✅ Total Quizzes: {len(quizzes)}")

        # Interactive view
        while True:
            try:
                quiz_id = input("\nEnter quiz ID to view details (or press Enter to exit): ").strip()
                if not quiz_id:
                    break

                cursor.execute("SELECT quiz_data FROM quiz_entries WHERE id = ?", (int(quiz_id),))
                result = cursor.fetchone()
                if result:
                    quiz_data = json.loads(result[0])
                    print(f"\n📋 Quiz Details for ID {quiz_id}:")
                    print(f"Title: {quiz_data.get('title', 'N/A')}")
                    print(f"Summary: {quiz_data.get('summary', 'N/A')}")
                    print(f"Key Entities: {', '.join(quiz_data.get('key_entities', []))}")
                    print(f"Questions: {len(quiz_data.get('questions', []))}")
                    for i, q in enumerate(quiz_data.get('questions', []), 1):
                        print(f"  {i}. {q['question']}")
                        print(f"     Answer: {q['answer']}")
                else:
                    print("❌ Quiz not found.")
            except ValueError:
                print("❌ Invalid ID.")
            except KeyboardInterrupt:
                break

        conn.close()

    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    connect_and_view()
