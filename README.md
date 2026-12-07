# Pão & Cia — Projeto acadêmico em Django

Site simples para uma padaria, desenvolvido com Django, Python, HTML e CSS.

## Funcionalidades
- Página inicial e catálogo de produtos por categoria.
- Carrinho de compras armazenado na sessão do navegador.
- Finalização de pedido com nome, telefone e endereço/retirada.
- Página de confirmação do pedido.
- Administração de produtos e pedidos pelo Django Admin.

## Como executar no VS Code (Windows)

1. Extraia o ZIP e abra a pasta `pao_e_cia_django` no VS Code.
2. Abra o terminal integrado.
3. Crie e ative um ambiente virtual:

   ```powershell
   py -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

   Se o comando `py` não funcionar, tente `python -m venv .venv`.

4. Instale as dependências:

   ```powershell
   pip install -r requirements.txt
   ```

5. Crie as tabelas do banco:

   ```powershell
   python manage.py migrate
   ```

6. Cadastre alguns produtos de exemplo:

   ```powershell
   python manage.py seed_products
   ```

7. (Opcional) Crie um usuário administrador:

   ```powershell
   python manage.py createsuperuser
   ```

8. Inicie o servidor:

   ```powershell
   python manage.py runserver
   ```

9. Abra `http://127.0.0.1:8000/` no navegador. O painel administrativo fica em
   `http://127.0.0.1:8000/admin/`.

## Observações
- O projeto usa SQLite, criado automaticamente pelo Django após `migrate`.
- O checkout registra o pedido no banco; não existe pagamento online integrado.
- Para publicação, não use `DEBUG=True` nem a chave secreta de desenvolvimento. A hospedagem
  exige configuração própria de segurança, banco e arquivos estáticos.
- Os textos e dados dos produtos são exemplos e podem ser alterados no painel administrativo.
