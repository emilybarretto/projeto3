-- Comandos para executar no DBeaver (MySQL)

-- 1. Criação do banco de dados
CREATE DATABASE IF NOT EXISTS nome_do_banco;

-- 2. Criação do usuário (ajuste 'usuario' e 'senha' conforme preferir ou use os do código)
-- Se quiser usar exatamente o que está no __init__.py original:
-- DB_USER: seu_usuario_do_banco
-- DB_PASSWORD: senha_do_usuario_do_banco
CREATE USER IF NOT EXISTS 'seu_usuario_do_banco'@'localhost' IDENTIFIED BY 'senha_do_usuario_do_banco';

-- 3. Conceder privilégios
GRANT ALL PRIVILEGES ON nome_do_banco.* TO 'seu_usuario_do_banco'@'localhost';

-- 4. Aplicar privilégios
FLUSH PRIVILEGES;
