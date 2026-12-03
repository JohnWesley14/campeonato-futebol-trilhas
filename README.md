# ⚽ Campeonato de Futebol - API REST

## Tema e Grupo

**Tema:** Campeonato de Futebol  
**Grupo:** Trilhas  

### Integrantes
| Nome | Papel |
|------|-------|
| (John Wesley Rabelo Vaz) | Líder |
| (Brendo Henry Raiol Fernandes) | Modelagem |
| (Carlos Eduardo do Nascimento Costa) | API |
| (Júlia Vitória da Silva Melo) | Qualidade |
| (Italo da Silva Soares Santos) | Documentação |

---

## Descrição do Problema

Este projeto é uma API REST para gerenciar partidas de um campeonato de futebol.
A API permite cadastrar jogadores com informações como nome, posição, time, idade e status.
É possível listar, criar, atualizar e remover jogadores, além de filtrar por atributos
e executar ações com regras de negócio.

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

## Tabela de Endpoints

| Verbo | Rota | Descrição | Status |
| :--- | :--- | :--- | :--- |
| `GET` | `/api/jogadores/` | Lista todos os jogadores cadastrados. | `200` |
| `POST` | `/api/jogadores/` | Cadastra um novo jogador no sistema. | `201` |
| `GET` | `/api/jogadores/{id}/` | Retorna os detalhes de um jogador específico. | `200` |
| `PUT` | `/api/jogadores/{id}/` | Substituição completa de um jogador. | `200` |
| `PATCH` | `/api/jogadores/{id}/` | Atualização parcial de um jogador. | `200` |
| `DELETE` | `/api/jogadores/{id}/` | Remove um jogador do sistema. | `204` |
| `POST` | `/api/jogadores/{id}/cartao_amarelo/` | Adiciona 1 cartão amarelo ao jogador. | `200` |
| `GET` | `/api/jogadores/resumo/` | Retorna estatísticas gerais dos jogadores. | `200` |

--- 
## Exemplos de Requisição e Resposta

### 1. Listar Jogadores (`GET /api/jogadores/`)

**Requisição:**
```http
GET /api/jogadores/
```

**Resposta (`200 OK`):**
```json
[
  {
    "id": 1,
    "nome": "Carlos Silva",
    "time": "Flamengo",
    "posicao": "atacante",
    "numero_camisa": 9,
    "gols": 5,
    "cartoes_amarelos": 1,
    "suspenso": false,
    "criado_em": "2026-11-29T22:30:00-03:00"
  }
]
```

### 2. Criar Jogador (`POST /api/jogadores/`)

**Requisição:**
```http
POST /api/jogadores/
```
```json
{
  "nome": "Marcos Rocha",
  "time": "Palmeiras",
  "posicao": "zagueiro",
  "numero_camisa": 2,
  "gols": 0,
  "cartoes_amarelos": 0,
  "suspenso": false
}
```

**Resposta (`201 Created`):**
```json
{
  "id": 2,
  "nome": "Marcos Rocha",
  "time": "Palmeiras",
  "posicao": "zagueiro",
  "numero_camisa": 2,
  "gols": 0,
  "cartoes_amarelos": 0,
  "suspenso": false,
  "criado_em": "2026-11-29T23:00:00-03:00"
}
```

### 3. Detalhar Jogador (`GET /api/jogadores/{id}/`)

**Requisição:**
```http
GET /api/jogadores/1/
```

**Resposta (`200 OK`):**
```json
{
  "id": 1,
  "nome": "Carlos Silva",
  "time": "Flamengo",
  "posicao": "atacante",
  "numero_camisa": 9,
  "gols": 5,
  "cartoes_amarelos": 1,
  "suspenso": false,
  "criado_em": "2026-11-29T22:30:00-03:00"
}
```

### 4. Substituir Jogador (`PUT /api/jogadores/{id}/`)

**Requisição:**
```http
PUT /api/jogadores/1/
```
```json
{
  "nome": "Carlos Silva",
  "time": "Flamengo",
  "posicao": "atacante",
  "numero_camisa": 9,
  "gols": 6,
  "cartoes_amarelos": 1,
  "suspenso": false
}
```

**Resposta (`200 OK`):**
```json
{
  "id": 1,
  "nome": "Carlos Silva",
  "time": "Flamengo",
  "posicao": "atacante",
  "numero_camisa": 9,
  "gols": 6,
  "cartoes_amarelos": 1,
  "suspenso": false,
  "criado_em": "2026-11-29T22:30:00-03:00"
}
```

### 5. Atualizar Parcialmente (`PATCH /api/jogadores/{id}/`)

**Requisição:**
```http
PATCH /api/jogadores/1/
```
```json
{
  "gols": 7
}
```

**Resposta (`200 OK`):**
```json
{
  "id": 1,
  "nome": "Carlos Silva",
  "time": "Flamengo",
  "posicao": "atacante",
  "numero_camisa": 9,
  "gols": 7,
  "cartoes_amarelos": 1,
  "suspenso": false,
  "criado_em": "2026-11-29T22:30:00-03:00"
}
```

### 6. Remover Jogador (`DELETE /api/jogadores/{id}/`)

**Requisição:**
```http
DELETE /api/jogadores/1/
```

**Resposta (`204 No Content`):**
```json
{}
```
*(Sem conteúdo no corpo da resposta)*

### 7. Ação Extra - Cartão Amarelo (`POST /api/jogadores/{id}/cartao_amarelo/`)

**Requisição:**
```http
POST /api/jogadores/2/cartao_amarelo/
```

**Resposta (`200 OK`):**
```json
{
  "cartoes_amarelos": 1
}
```

### 8. Rota Auxiliar - Resumo (`GET /api/jogadores/resumo/`)

**Requisição:**
```http
GET /api/jogadores/resumo/
```

**Resposta (`200 OK`):**
```json
{
  "total": 2,
  "media_gols": 3.5,
  "total_gols": 2,
  "por_posicao": [
    {
      "posicao": "atacante",
      "qtd": 1
    },
    {
      "posicao": "zagueiro",
      "qtd": 1
    }
  ]
}
```
## 🧪 Prints dos Testes (Thunder Client)

Abaixo estão as evidências dos testes realizados no **Thunder Client**:

### 1. Listar Jogadores (`GET /api/jogadores/`)
![Listar Jogadores](fotos/Listar%20Jogadores%20(GET).jpeg)

### 2. Cadastrar Jogador (`POST /api/jogadores/`)
![Cadastrar Jogador](fotos/Cadastrar%20jogador%20(POST).jpeg)

### 3. Erro de Validação (`POST /api/jogadores/`)
![Erro de Validação](fotos/Erro%20de%20Validação%20(POST%20inválido-400).jpeg)

### 4. ID Inexistente (`GET /api/jogadores/{id}/`)
![ID Inexistente](fotos/ID%20inexistente%20(GET-400).jpeg)

## Estrutura do Projeto

```
campeonato-futebol-trilhas/
├── config/                  # Projeto Django (settings, urls, wsgi, asgi)
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── jogadores/               # App principal (a ser implementado)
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
