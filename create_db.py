import sqlite3

def get_connection():

    # definiera länken och pekaren
    connection = sqlite3.connect('quizdata.db')
    cursor = connection.cursor()
    cursor.execute("PRAGMA foreign_keys = ON")
    return connection

def create_tables(connection):
    cursor = connection.cursor()

    # skapa frågetabell med frågenummer som PK och frågetext
    command1 = """CREATE TABLE IF NOT EXISTS
    questions(q_number INTEGER PRIMARY KEY, q_text TEXT NOT NULL)"""
    cursor.execute(command1)

    # skapa svarstabell med svars id, frågenummer (främmande nyckel), svarstext och rättning
    command2 = """CREATE TABLE IF NOT EXISTS
    answers(a_id INTEGER PRIMARY KEY, q_number INTEGER NOT NULL, a_text TEXT NOT NULL,
    is_correct INTEGER NOT NULL DEFAULT 0 CHECK (is_correct IN (0,1)),
    FOREIGN KEY (q_number) REFERENCES questions(q_number))"""
    cursor.execute(command2)

    connection.commit()

def seed_data(connection):
    cursor = connection.cursor()

    # skapa lista med frågor och svar där varje frågenummer har 4 egna alternativ som svar

    quiz_data = [
        ("När släpptes Star Wars: Revenge of the Sith?", [
            ("a) 2000", 0,),
            ("b) 1987", 0,),
            ("c) 2005", 1,),
            ("d) 2015", 0,),
        ]),
        ("Vad blir 7 * 7?", [
            ("a) 49", 0,),
            ("b) 77", 1,),
            ("c) 63", 0,),
            ("d) 41", 0,),
        ]),
        ("Vilket är världens största djur?", [
            ("a) Myra", 0,),
            ("b) Blåval", 1,),
            ("c) Elefant", 0,),
            ("d) Giraff", 0,),
        ]),
    ]

 

    for q_text, answers in quiz_data:
        cursor.execute("INSERT INTO questions(q_text) VALUES (?)", (q_text,))
        q_number = cursor.lastrowid

        answers_insert = []
        for a_text, is_correct in answers:
            answers_insert.append((q_number, a_text, is_correct))
        cursor.executemany("INSERT INTO answers(q_number, a_text, is_correct) VALUES (?, ?, ?)", answers_insert)


    connection.commit()

if __name__ == "__main__":
    connection = get_connection()
    create_tables(connection)
    seed_data(connection)
    connection.close()