import mysql.connector

conexao = mysql.connector.connect(
host='localhost',
user='root',
password='ceub123456',
database='bdloja',
)
cursor = conexao.cursor()

#CRUD

cursor.close()
conexao.close()

#CREATE
#nome_produto = "chocolate"
#valor = 12
#comando = f'INSERT INTO vendas (nome_produto, valor) VALUES ("{nome_produto}", {valor})'
#cursor.execute(comando)
#conexao.commit()

# READ
# comando = f'SELECT * FROM vendas'
# cursor.execute(comando)
# resultado = cursor.fetchall() # ler o banco de dados
# print(resultado)


# UPDATE
# nome_produto = "colocar nome do produto"
# valor = "colocar valor do produto"
# comando = f'UPDATE vendas SET valor = {valor} WHERE nome_produto = "{nome_produto}"'
# cursor.execute(comando)
# conexao.commit() # edita o banco de dados

# DELETE
#nome_produto = "cerol"
#comando = f'DELETE FROM vendas WHERE nome_produto = "{nome_produto}"'
#cursor.execute(comando)
#conexao.commit() # edita o banco de dados