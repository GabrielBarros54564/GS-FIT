from contextlib import closing

from psycopg2 import Error

from conexao import abrir_conexao


def testar_conexao():
    try:
        with closing(abrir_conexao()) as conexao:
            with conexao.cursor() as cursor:
                cursor.execute("SELECT current_database(), current_user")
                banco, usuario = cursor.fetchone()
                print(f"Conectado ao banco {banco} como {usuario}")
                cursor.execute(
                    "SELECT to_regclass('public.aluno'), to_regclass('public.instrutor'), "
                    "to_regclass('public.treino'), to_regclass('public.usuario')"
                )
                tabelas = cursor.fetchone()
                print("Tabelas esperadas:", tabelas)
                print("Estrutura encontrada." if all(tabelas) else "Faltam tabelas.")
    except Error:
        print("Falha ao acessar o banco. Confira o arquivo .env e a conexão.")


if __name__ == "__main__":
    testar_conexao()
