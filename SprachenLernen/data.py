import sqlite3
import json
import random

# Zentrale Konfiguration
db = "data.db"
SatzTable = "data_sentence"
WordTable = "data_words"

def setup_db():
    """Initialisiert die Datenbanktabellen."""
    conn = sqlite3.connect(db)
    cursor = conn.cursor()

    # Tabelle für Wörter
    cursor.execute(f"""
        CREATE TABLE IF NOT EXISTS {WordTable} (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            word TEXT NOT NULL UNIQUE,
            translation TEXT,
            word_type TEXT NOT NULL,
            state INTEGER,
            ranking INTEGER,
            extras JSON
        );
    """)

    # Tabelle für Sätze
    cursor.execute(f"""
        CREATE TABLE IF NOT EXISTS {SatzTable} (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sentence TEXT NOT NULL UNIQUE,
            translation TEXT,
            exchangeable_word TEXT NOT NULL,
            unit TEXT NOT NULL,
            complexity_lvl INTEGER NOT NULL,
            state INTEGER,
            ranking INTEGER,
            extras JSON
        );
    """)

    conn.commit()
    conn.close()

# --- FUNKTIONEN FÜR WÖRTER ---

def add_words(word_data):
    """Erwartet: (word, translation, word_type, state, ranking, extras_dict)"""
    with sqlite3.connect(db) as conn:
        cursor = conn.cursor()
        data_list = list(word_data)
        data_list[5] = json.dumps(data_list[5])
        sql = f"INSERT OR IGNORE INTO {WordTable} (word, translation, word_type, state, ranking, extras) VALUES (?, ?, ?, ?, ?, ?)"
        cursor.execute(sql, data_list)
        conn.commit()

def get_word(word_name):
    with sqlite3.connect(db) as conn:
        cursor = conn.cursor()
        sql = f"SELECT word, translation, word_type, state, ranking, extras FROM {WordTable} WHERE word = ?"
        cursor.execute(sql, (word_name,))
        row = cursor.fetchone()
        if row:
            return {
                "word": row[0], "translation": row[1], "word_type": row[2],
                "state": row[3], "ranking": row[4], "extras": json.loads(row[5])
            }
        return None

def del_word(word_name):
    with sqlite3.connect(db) as conn:
        cursor = conn.cursor()
        sql = f"DELETE FROM {WordTable} WHERE word = ?"
        cursor.execute(sql, (word_name,))
        conn.commit()

def get_state_active(state):
    with sqlite3.connect(db) as conn:
        cursor = conn.cursor()
        sql = f"SELECT word, translation, word_type, state, ranking, extras FROM {WordTable} WHERE state = ?"
        cursor.execute(sql, (state,))
        rows = cursor.fetchall()
        return [{
            "word": r[0], "translation": r[1], "word_type": r[2],
            "state": r[3], "ranking": r[4], "extras": json.loads(r[5])
        } for r in rows]

def word_update_ranking(word, amount):
    res = get_word(word)
    if res:
        with sqlite3.connect(db) as conn:
            cursor = conn.cursor()
            sql = f"UPDATE {WordTable} SET ranking = ranking + ? WHERE word = ?"
            cursor.execute(sql, (amount, res["word"]))
            conn.commit()

# --- FUNKTIONEN FÜR SÄTZE ---

def add_sentence(sentence_data):
    """Erwartet: (sentence, translation, ex_word, unit, comp_lvl, state, ranking, extras_dict)"""
    with sqlite3.connect(db) as conn:
        cursor = conn.cursor()
        data_list = list(sentence_data)
        data_list[7] = json.dumps(data_list[7])
        sql = f"INSERT OR IGNORE INTO {SatzTable} (sentence, translation, exchangeable_word, unit, complexity_lvl, state, ranking, extras) VALUES (?, ?, ?, ?, ?, ?, ?, ?)"
        cursor.execute(sql, data_list)
        conn.commit()

def get_sentence(sentence_text):
    with sqlite3.connect(db) as conn:
        cursor = conn.cursor()
        sql = f"SELECT sentence, translation, exchangeable_word, unit, complexity_lvl, state, ranking, extras FROM {SatzTable} WHERE sentence = ?"
        cursor.execute(sql, (sentence_text,))
        row = cursor.fetchone()
        if row:
            return {
                "sentence": row[0], "translation": row[1], "exchangeable_word": row[2],
                "unit": row[3], "complexity_lvl": row[4], "state": row[5],
                "ranking": row[6], "extras": json.loads(row[7])
            }
        return None

def sentence_update_ranking(sentence_text, amount):
    res = get_sentence(sentence_text)
    if res:
        with sqlite3.connect(db) as conn:
            cursor = conn.cursor()
            sql = f"UPDATE {SatzTable} SET ranking = ranking + ? WHERE sentence = ?"
            cursor.execute(sql, (amount, res["sentence"]))
            conn.commit()

def get_state_active_sentences(state):
    with sqlite3.connect(db) as conn:
        cursor = conn.cursor()
        sql = f"SELECT sentence, translation, exchangeable_word, unit, complexity_lvl, state, ranking, extras FROM {SatzTable} WHERE state = ?"
        cursor.execute(sql, (state,))
        rows = cursor.fetchall()
        return [{
            "sentence": r[0], "translation": r[1], "exchangeable_word": r[2],
            "unit": r[3], "complexity_lvl": r[4], "state": r[5], "ranking": r[6],
            "extras": json.loads(r[7])
        } for r in rows]

def get_random_sentence():
    active = get_state_active_sentences(1)
    return random.choice(active) if active else None

# --- IMPORT FUNKTIONEN ---

def get_words_txt():
    returnlist = []
    try:
        with open('words_txt.txt', "r", encoding="utf-8") as file:
            for line in file:
                word_info = line.strip().split(".", 5)
                if len(word_info) == 6:
                    returnlist.append((word_info[0], word_info[1], word_info[2], int(word_info[3]), int(word_info[4]), json.loads(word_info[5])))
        return returnlist
    except FileNotFoundError:
        return []

def get_sentence_txt():
    returnlist = []
    try:
        with open('sentences.txt', "r", encoding="utf-8") as file:
            for line in file:
                info = line.strip().split(";", 7)
                if len(info) == 8:
                    returnlist.append((info[0], info[1], info[2], info[3], int(info[4]), int(info[5]), int(info[6]), json.loads(info[7])))
        return returnlist
    except FileNotFoundError:
        return []


def get_random_word():
    active = get_state_active(1)
    return random.choice(active) if active else None

def get_translation_list(word):
    return word.lower().split("/")


# Initialisierung
setup_db()