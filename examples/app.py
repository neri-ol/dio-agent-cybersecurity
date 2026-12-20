# Exemplo VULNERÁVEL (apenas para estudo em laboratório)
def login_vulneravel(cursor, usuario, senha):
    query = f"SELECT * FROM usuarios WHERE usuario = '{usuario}' AND senha = '{senha}'"
    cursor.execute(query)
    return cursor.fetchone()


# Exemplo CORRIGIDO (consulta parametrizada)
def login_seguro(cursor, usuario, senha):
    query = "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?"
    cursor.execute(query, (usuario, senha))
    return cursor.fetchone()
