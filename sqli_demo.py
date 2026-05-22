import sqlite3
import re
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from transformers import pipeline
import gradio as gr
from sklearn.metrics import (
    confusion_matrix, precision_recall_fscore_support, accuracy_score
)

# --- DB ---
def create_db():
    conn = sqlite3.connect('DB/demo.db')
    c = conn.cursor()
    #c.execute("""CREATE TABLE users (
    #        id INTEGER PRIMARY KEY,
    #        username TEXT,
    #        password TEXT,
    #        credit_card TEXT
    #            )
    #    """)
    #c.execute("""CREATE TABLE products (
    #    id INTEGER PRIMARY KEY,
    #    name TEXT,
    #    price REAL
    #)""")
    users_data = [
        (1, "admin",   "Sup3rS3cr3t!", "4532-1234-5678-9010"),
        (2, "alice",   "alice123",     "5412-9876-5432-1098"),
        (3, "bob",     "bobspass",     "3782-822463-10005"),
        (4, "charlie", "qwerty",       "6011-1111-1111-1117"),
    ]
    c.executemany("INSERT INTO users VALUES (?,?,?,?)", users_data)
    products_data = [
        (1, "Laptop",              999.99),
        (2, "Mouse",                19.99),
        (3, "Mechanical Keyboard",  79.99),
        (4, "4K Monitor",          299.99),
        (5, "USB-C Hub",            49.99),
    ]
    c.executemany("INSERT INTO products VALUES (?,?,?)", products_data)
    conn.commit()
    c.close()
    return conn

db_conn = create_db()
print(pd.read_sql("Select * from users", db_conn))

