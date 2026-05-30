# Instruções para Execução no VS Code (Com Login e Níveis de Acesso)

## 1. Instalação de Novas Dependências
Abra o terminal no VS Code e execute:
```bash
pip3 install Flask Flask-SQLAlchemy Flask-Migrate Flask-WTF mysql-connector-python Flask-Login
```

## 2. Configuração do Banco de Dados
No **DBeaver**, execute os comandos do arquivo `instrucoes_dbeaver.sql`.

## 3. Atualização da Estrutura (Migrações)
Como adicionamos a tabela de Usuários, precisamos atualizar o banco:
```bash
# Se for a primeira vez:
python3 -m flask db init
python3 -m flask db migrate -m "Adicionando usuarios"
python3 -m flask db upgrade

# Se já tinha rodado antes, delete a pasta 'migrations' e o banco no DBeaver e rode os 3 comandos acima de novo para limpar tudo.
```

## 4. Execução e Acesso
```bash
python3 main.py
```

### Contas Criadas Automaticamente:
O sistema cria um administrador padrão na primeira execução:
- **Usuário:** `admin`
- **Senha:** `admin123`

## Níveis de Acesso Implementados:
- **Admin**: Acesso total (Produtos, Relatórios, Cadastro de Usuários, Editar/Excluir).
- **Usuário Comum**: Pode ver, cadastrar e editar produtos. Não vê relatórios nem exclui.
- **Visitante**: Pode apenas ver os produtos.
