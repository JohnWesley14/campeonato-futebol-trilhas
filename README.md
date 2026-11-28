# ⚽ Campeonato de Futebol - API REST

## Tema e Grupo

**Tema:** Campeonato de Futebol  
**Grupo:** Trilhas  

### Integrantes
| Nome | Papel |
|------|-------|
| (Nome do Líder) | Líder / Integrador |
| (Nome) | Modelagem |
| (Nome) | API |
| (Nome) | Qualidade |
| (Nome) | Documentação |

---

## Descrição do Problema

Este projeto é uma API REST para gerenciar partidas de um campeonato de futebol.
A API permite cadastrar jogos com informações como times, placar, data, local e status da partida.
É possível listar, criar, atualizar e remover jogos, além de filtrar por status
e executar ações como finalizar uma partida com regras de negócio.

---

## Como Instalar e Rodar

### Pré-requisitos
- Python 3.10+
- Git

### Passo a passo

```bash
# 1. Clonar o repositório
git clone https://github.com/JohnWesley14/campeonato-futebol-trilhas.git
cd campeonato-futebol-trilhas

# 2. Criar e ativar o ambiente virtual
python -m venv venv

# No Windows:
.\venv\Scripts\activate

# No Linux/Mac:
source venv/bin/activate

# 3. Instalar as dependências
pip install -r requirements.txt

# 4. Aplicar as migrations
python manage.py migrate

# 5. Criar o superusuário para acessar o admin
python manage.py createsuperuser

# 6. Rodar o servidor
python manage.py runserver
```

A API estará disponível em `http://127.0.0.1:8000/api/`  
O painel admin estará em `http://127.0.0.1:8000/admin/`

---

## Estrutura do Projeto

```
campeonato-futebol-trilhas/
├── config/                  # Projeto Django (settings, urls, wsgi, asgi)
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── jogos/                   # App principal (a ser implementado)
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   ├── tests.py
│   └── migrations/
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```
