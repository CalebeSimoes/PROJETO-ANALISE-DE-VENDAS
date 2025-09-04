import sqlite3

# Conectar ao banco (cria se não existir)
conn = sqlite3.connect('vendas.db')
cursor = conn.cursor()

# Criar tabela
cursor.execute('''
CREATE TABLE IF NOT EXISTS vendas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    data_venda DATE,
    categoria TEXT,
    valor_venda REAL,
    quantidade INTEGER,
    vendedor TEXT
)
''')