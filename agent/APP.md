# Relatório de AppSec — `agent/app.py`

## Vulnerabilidade crítica encontrada
**SQL Injection (SQLi)** na linha 7 (versão original do código).

```python
query = f"SELECT * FROM users WHERE username= '{user}' AND password= '{password}'"
cursor.execute(query)
```

Os parâmetros `user` e `password` são injetados diretamente na query SQL por interpolação de string (f-string), sem sanitização nem uso de parâmetros. Um atacante controla ambos os valores e pode alterar a lógica da consulta.

## Como um atacante explora
Enviando credenciais maliciosas nos campos de login, por exemplo:

- **Bypass de autenticação:** `user = admin' --` e `password = qualquercoisa`
  Resulta em: `... WHERE username= 'admin' --' AND password= 'qualquercoisa'`, comentando o restante da query e autenticando como `admin` sem senha.
- **Extração de dados:** `user = ' UNION SELECT 1, senha FROM users --` para ler senhas de outros usuários.
- **Destruição de dados:** `user = '; DROP TABLE users; --` para apagar a tabela.

## Técnica MITRE ATT&CK
**T1190 — Exploit Public-Facing Application**: o ponto de entrada público (formulário/login) é explorado via injeção SQL para executar comandos não intencionais no banco de dados, podendo levar a exfiltração de dados (T1048) ou impacto na integridade/disponibilidade.

## Correção aplicada
Substituí a montagem da query por **prepared statement** com placeholders `?`, passando os valores como parâmetros ao `execute`. O driver do `sqlite3` escapa os valores automaticamente, neutralizando a injeção.

Estado atual do arquivo `agent/app.py`:

```python
import sqlite3

def fazer_login(user, password):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    query = "SELECT * FROM users WHERE username = ? AND password = ?"
    cursor.execute(query, (user, password))
    result = cursor.fetchone()

    conn.close()

    if result:
        return "acesso permitido."
    else:
        return "acesso negado."
```

## Recomendação adicional (fora do escopo da falha crítica)
O código compara a senha em texto plano (`password = ?`). Mesmo com o SQLi corrigido, recomendo armazenar senhas com hash forte (bcrypt ou Argon2) e comparar o hash, nunca a senha pura. Isso exige adicionar uma dependência (ex.: `bcrypt`) e ajustar o fluxo de cadastro/login — considere isso na próxima iteração.

## Resumo
SQLi crítico eliminado com parameterized query. Arquivo verificado após a edição. Falta apenas a adoção de hash de senha para completar a boa prática de autenticação.