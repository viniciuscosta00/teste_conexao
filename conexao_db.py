import psycopg2
from psycopg2 import OperationalError


# credenciais do banco (strings, sem vírgulas)
DB_USER = 'postgres'
DB_PASSWORD = 'wcc@2023'
DB_NAME = 'teste_conexao'
DB_HOST = 'localhost'
DB_PORT = '5432'


def conectar():
    """Tenta retornar uma conexão psycopg2.

    Retorna um objeto connection se bem sucedido, ou None em caso de falha.
    """
    try:
        conexao = psycopg2.connect(
            user=DB_USER,
            password=DB_PASSWORD,
            dbname=DB_NAME,
            host=DB_HOST,
            port=DB_PORT,
        )
        # Opcional: setar autocommit se for só testes
        conexao.autocommit = True
        print("Conexão bem sucedida")
        return conexao

    except OperationalError as e:
        print("Erro ao tentar conectar ao postgres:", e)
        print("Verifique se o servidor postgres está ativo e se as credenciais estão corretas")
        return None


if __name__ == '__main__':
    print("Estabelecendo conexão")
    conexao_ativa = conectar()

    if conexao_ativa:
        print("Conexão realizada!")
        try:
            # imprime versão do servidor como sanity check
            with conexao_ativa.cursor() as cur:
                cur.execute('SELECT version();')
                ver = cur.fetchone()
                print('Postgres version:', ver)
        finally:
            conexao_ativa.close()
            print("Conexão fechada")
    else:
        print("Conexão falhada")