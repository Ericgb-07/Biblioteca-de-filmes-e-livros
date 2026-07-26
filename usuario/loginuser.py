import mysql.connector
from werkzeug.security import generate_password_hash, check_password_hash
import random


def database(): 
    try:
        return mysql.connector.connect(
        host='localhost',
        user='root',
        password='root',
        database='Biblioteca'
        )
    except mysql.connector.Error:
        print('erro de conexão com o Banco de dados')


def criartabela ():
    conexao = database()
    cursor = conexao.cursor()

    cursor.execute("""
            CREATE TABLE IF NOT EXISTS usuarios (
                   id INT PRIMARY KEY,
                   nome VARCHAR(50) NOT NULL,
                   email VARCHAR(50) NOT NULL
                   senha VARCHAR(16) NOT NULL
                   )
        """)

    conexao.commit()
    cursor.close()
    conexao.close()


def criaruser():
    while True:
        usernome = input('Digite seu nome')
        if len(usernome) > 50:
            print('O limite de caracteres para o nome é 50. Tente novamente!')
        else:
            break

    validos = ['@gmail.com', '@outlook.com', '@hotmail.com']
    while True:
        useremail = input('Digite seu e mail')
        flag = False
        for i in range(len(validos)):
            if validos[i] in useremail:
                flag = True
        if len(useremail) > 50 or flag == False:
            print('Email contém mais de 50 caracteres ou é inválido. Tente novamente!')
        else:
            break
          

    while True:
        usersenha = input('Digite a Senha: ')
        if len(usersenha) < 8 or len(usersenha) > 16:
            print('A senha deve conter mais que 8 caracteres e deve ser menor ou igual a 16 caracteres. Tente novamente!')
        else:
            break

    userid = random.randint(1000000000, 9999999999)

    conexao = database()
    cursor = conexao.cursor()

    criartabela()

    cursor.execute ("""
            INSERT INTO usuarios (id, nome, email, senha) VALUES (%s, %s, %s, %s)""",
                    (userid, usernome, useremail, generate_password_hash(usersenha))
)

    
def login():
    conexao = database()
    cursor = conexao.cursor()

    loginemail = 