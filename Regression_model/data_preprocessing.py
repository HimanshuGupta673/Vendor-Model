import  pandas as pd
import sqlite3
import seaborn
import matplotlib.pyplot as plt

conn = sqlite3.connect("ML/Freight prediction model/Data/inventory.db")
tables = pd.read_sql_query("select name from sqlite_master where type = 'table'",conn)

print(tables)