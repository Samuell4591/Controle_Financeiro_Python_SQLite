import sqlite3  

conn = sqlite3.connect("controle_financeiro.db")
cursor = conn.cursor() 

cursor.execute("""
CREATE TABLE IF NOT EXISTS transacoes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    descricao TEXT,
    valor REAL
)
""")
conn.commit()

while True:
    print("\n1- Adicionar transação")
    print("2- Ver transações")
    print("3- Sair")
    escolha = input("Escolha uma opção: ")

    if escolha == "1":
        descricao = input("Descrição da transação: ")
        valor = float(input("Valor: "))
        cursor.execute("INSERT INTO transacoes (descricao, valor) VALUES (?, ?)", (descricao, valor))
        conn.commit()
        print("Transação adicionada!")
    elif escolha == "2":
        cursor.execute("SELECT * FROM transacoes")
        for linha in cursor.fetchall():
            print(linha)
    elif escolha == "3":
        break
    else:
        print("Opção inválida!")

conn.close() 
