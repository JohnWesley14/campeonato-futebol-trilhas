# ⚽ Campeonato de Futebol - API REST

## Tema e Grupo

**Tema:** Campeonato de Futebol  
**Grupo:** Trilhas

### Integrantes
| Nome | Papel |
|------|-------|
| John Wesley Rabelo Vaz | Líder |
| Brendo Henry Raiol Fernandes | Modelagem |
| Carlos Eduardo do Nascimento Costa | API |
| Júlia Vitória da Silva Melo | Qualidade |
| Italo da Silva Soares Santos | Documentação |

---

## Descrição do Problema

API REST para gerenciar um campeonato de futebol. Permite cadastrar **times**, **jogadores**, **partidas** e **gols**, com os relacionamentos entre eles e ações com regras de negócio, como aplicar cartão amarelo. Os dados são guardados em um banco MySQL.

---

## Como Instalar e Rodar

### Pré-requisitos
- Python 3.10+
- Git
- Docker e Docker Compose (o banco é MySQL 8.0)

### Passo a passo

```bash
# 1. Clonar o repositório
git clone https://github.com/JohnWesley14/campeonato-futebol-trilhas.git
cd campeonato-futebol-trilhas

# 2. Copiar o arquivo de variáveis de ambiente
cp .env.example .env          # Linux/Mac
copy .env.example .env        # Windows

# Abra o .env e troque as senhas de exemplo (veja o aviso abaixo)

# 3. Subir o banco de dados no Docker
docker compose up -d

# 4. Criar e ativar o ambiente virtual
python -m venv venv
source venv/bin/activate      # Linux/Mac
.\venv\Scripts\activate       # Windows

# 5. Instalar as dependências
pip install -r requirements.txt

# 6. Aplicar as migrations
python manage.py migrate

# 7. Criar o superusuário para acessar o admin
python manage.py createsuperuser

# 8. Rodar o servidor
python manage.py runserver
```

> No `.env`, os valores de `DB_NAME`, `DB_USER` e `DB_PASSWORD` precisam ser iguais aos de `MYSQL_DATABASE`, `MYSQL_USER` e `MYSQL_PASSWORD`. Se a porta 3306 já estiver em uso, altere `MYSQL_PORT` e `DB_PORT` para o mesmo valor.

> Se o passo 6 falhar por conexão recusada, aguarde alguns segundos até o MySQL terminar de iniciar e tente de novo.

A API estará disponível em `http://127.0.0.1:8000/api/`  
O painel admin estará em `http://127.0.0.1:8000/admin/`

---

## Diagrama ER

```mermaid
erDiagram
    TIME ||--o{ JOGADOR : "tem"
    TIME ||--o{ PARTIDA : "mandante"
    TIME ||--o{ PARTIDA : "visitante"
    JOGADOR ||--o{ GOL : "marca"
    PARTIDA ||--o{ GOL : "possui"

    TIME {
        int id PK
        string nome UK
        string cidade
        int fundacao_ano
        string cor_principal
    }
    JOGADOR {
        int id PK
        int time_id FK
        string nome
        string posicao
        int numero_camisa
        int gols
        int cartoes_amarelos
        boolean suspenso
        datetime criado_em
    }
    PARTIDA {
        int id PK
        int mandante_id FK
        int visitante_id FK
        datetime data_hora
        string local
        int rodada
        string status
    }
    GOL {
        int id PK
        int jogador_id FK
        int partida_id FK
        int minuto
        string tipo
        string tempo
        string observacao
    }
```

---

## Entidades

| Entidade | Campos próprios | Observações |
| :--- | :--- | :--- |
| **Time** | `nome` (único), `cidade`, `fundacao_ano`, `cor_principal` | Ordenado por nome |
| **Jogador** | `nome`, `posicao`, `numero_camisa`, `gols`, `cartoes_amarelos`, `suspenso`, `criado_em` | `gols` é um número guardado no próprio jogador, independente da tabela Gol |
| **Partida** | `data_hora`, `local`, `rodada`, `status` (`agendada`, `finalizada`) | Única por (mandante, visitante, rodada). Ordenada da mais recente para a mais antiga |
| **Gol** | `minuto`, `tipo` (`normal`, `penalti`, `falta`, `contra`), `tempo` (`primeiro`, `segundo`), `observacao` (opcional) | Ordenado por partida e minuto |

## Relacionamentos e `on_delete`

| Relação | Tipo | `on_delete` | `related_name` | Motivo |
| :--- | :---: | :---: | :--- | :--- |
| `Jogador.time` → Time | N:1 | `PROTECT` | `jogadores` | Um time com jogadores não pode ser apagado. Evita deixar jogadores sem time ou apagá-los por engano |
| `Partida.mandante` → Time | N:1 | `PROTECT` | `partidas_mandante` | Um time que já jogou tem histórico de partidas que não pode sumir |
| `Partida.visitante` → Time | N:1 | `PROTECT` | `partidas_visitante` | Mesmo motivo do mandante. O `related_name` é diferente porque as duas FKs apontam para o mesmo model |
| `Gol.jogador` → Jogador | N:1 | `PROTECT` | `gols_marcados` | Apagar o jogador alteraria a artilharia. O nome não pode ser `gols`, pois Jogador já tem um campo com esse nome |
| `Gol.partida` → Partida | N:1 | `CASCADE` | `gols` | O gol só existe dentro da partida. Se a partida for apagada, seus gols são apagados junto |

---

## Banco de Dados (DBeaver)

Tabelas criadas no MySQL e diagrama gerado pelo DBeaver (View Diagram).

![Banco de dados no DBeaver - imagem 1](fotos/Conjunto.jpeg)

![Banco de dados no DBeaver - imagem 2](fotos/Pre_fluxo.jpeg)

---

## Tabela de Endpoints

### Jogadores

| Verbo | Rota | Descrição | Status |
| :--- | :--- | :--- | :---: |
| `GET` | `/api/jogadores/` | Lista os jogadores | `200` |
| `POST` | `/api/jogadores/` | Cadastra um jogador | `201` |
| `GET` | `/api/jogadores/{id}/` | Detalha um jogador | `200` |
| `PUT` | `/api/jogadores/{id}/` | Substitui um jogador | `200` |
| `PATCH` | `/api/jogadores/{id}/` | Atualiza parcialmente | `200` |
| `DELETE` | `/api/jogadores/{id}/` | Remove um jogador | `204` |
| `POST` | `/api/jogadores/{id}/cartao_amarelo/` | Adiciona 1 cartão amarelo | `200` |
| `GET` | `/api/jogadores/resumo/` | Estatísticas gerais dos jogadores | `200` |

### Times

| Verbo | Rota | Descrição | Status |
| :--- | :--- | :--- | :---: |
| `GET` | `/api/times/` | Lista os times | `200` |
| `POST` | `/api/times/` | Cadastra um time | `201` |
| `GET` | `/api/times/{id}/` | Detalha um time | `200` |
| `PUT` | `/api/times/{id}/` | Substitui um time | `200` |
| `PATCH` | `/api/times/{id}/` | Atualiza parcialmente | `200` |
| `DELETE` | `/api/times/{id}/` | Remove um time | `204` |

### Partidas

| Verbo | Rota | Descrição | Status |
| :--- | :--- | :--- | :---: |
| `GET` | `/api/partidas/` | Lista as partidas | `200` |
| `POST` | `/api/partidas/` | Cadastra uma partida | `201` |
| `GET` | `/api/partidas/{id}/` | Detalha uma partida | `200` |
| `PUT` | `/api/partidas/{id}/` | Substitui uma partida | `200` |
| `PATCH` | `/api/partidas/{id}/` | Atualiza parcialmente | `200` |
| `DELETE` | `/api/partidas/{id}/` | Remove uma partida e seus gols | `204` |

### Gols

| Verbo | Rota | Descrição | Status |
| :--- | :--- | :--- | :---: |
| `GET` | `/api/gols/` | Lista os gols | `200` |
| `POST` | `/api/gols/` | Registra um gol | `201` |
| `GET` | `/api/gols/{id}/` | Detalha um gol | `200` |
| `PUT` | `/api/gols/{id}/` | Substitui um gol | `200` |
| `PATCH` | `/api/gols/{id}/` | Atualiza parcialmente | `200` |
| `DELETE` | `/api/gols/{id}/` | Remove um gol | `204` |

> Excluir um time com jogadores ou partidas, ou um jogador com gols, retorna `409 Conflict`:
>
> `{"detail": "Não é possível excluir este registro porque existem registros relacionados."}`

### Filtros da listagem de jogadores

| Parâmetro | Filtra por | Exemplo |
| :--- | :--- | :--- |
| `nome` | Parte do nome, sem diferenciar maiúsculas | `/api/jogadores/?nome=ped` |
| `time` | `id` do time | `/api/jogadores/?time=1` |
| `posicao` | `goleiro`, `zagueiro`, `meia` ou `atacante` | `/api/jogadores/?posicao=atacante` |
| `gols` | Quantidade exata de gols | `/api/jogadores/?gols=2` |

### Regra do cartão amarelo

O 1º e o 2º cartão retornam `200`. O 3º cartão suspende o jogador e retorna `400`, assim como qualquer cartão aplicado a um jogador já suspenso.

---

## Exemplos de JSON

### Time (`POST /api/times/`)

```json
{
  "nome": "Flamengo",
  "cidade": "Rio de Janeiro",
  "fundacao_ano": 1895,
  "cor_principal": "Vermelho"
}
```

Resposta (`201 Created`):

```json
{
  "id": 1,
  "nome": "Flamengo",
  "cidade": "Rio de Janeiro",
  "fundacao_ano": 1895,
  "cor_principal": "Vermelho"
}
```

### Jogador, com a chave estrangeira `time` (`POST /api/jogadores/`)

```json
{
  "nome": "Pedro",
  "time": 1,
  "posicao": "atacante",
  "numero_camisa": 9,
  "gols": 2
}
```

Resposta (`201 Created`):

```json
{
  "id": 1,
  "nome": "Pedro",
  "time": 1,
  "posicao": "atacante",
  "numero_camisa": 9,
  "gols": 2,
  "cartoes_amarelos": 0,
  "suspenso": false,
  "criado_em": "2026-12-02T21:04:30.298782-03:00"
}
```

### Jogador: demais verbos

#### Listar (`GET /api/jogadores/`), resposta `200 OK`

```json
[
  {
    "id": 1,
    "nome": "Pedro",
    "time": 1,
    "posicao": "atacante",
    "numero_camisa": 9,
    "gols": 2,
    "cartoes_amarelos": 0,
    "suspenso": false,
    "criado_em": "2026-12-02T21:04:30.298782-03:00"
  }
]
```

#### Detalhar (`GET /api/jogadores/1/`), resposta `200 OK`

```json
{
  "id": 1,
  "nome": "Pedro",
  "time": 1,
  "posicao": "atacante",
  "numero_camisa": 9,
  "gols": 2,
  "cartoes_amarelos": 0,
  "suspenso": false,
  "criado_em": "2026-12-02T21:04:30.298782-03:00"
}
```

#### Substituir (`PUT /api/jogadores/1/`)

```json
{
  "nome": "Pedro",
  "time": 1,
  "posicao": "atacante",
  "numero_camisa": 9,
  "gols": 3,
  "cartoes_amarelos": 0,
  "suspenso": false
}
```

Resposta (`200 OK`):

```json
{
  "id": 1,
  "nome": "Pedro",
  "time": 1,
  "posicao": "atacante",
  "numero_camisa": 9,
  "gols": 3,
  "cartoes_amarelos": 0,
  "suspenso": false,
  "criado_em": "2026-12-02T21:04:30.298782-03:00"
}
```

#### Atualizar parcialmente (`PATCH /api/jogadores/1/`)

```json
{
  "gols": 4
}
```

Resposta (`200 OK`):

```json
{
  "id": 1,
  "nome": "Pedro",
  "time": 1,
  "posicao": "atacante",
  "numero_camisa": 9,
  "gols": 4,
  "cartoes_amarelos": 0,
  "suspenso": false,
  "criado_em": "2026-12-02T21:04:30.298782-03:00"
}
```

#### Remover (`DELETE /api/jogadores/1/`)

Resposta `204 No Content`, sem corpo.

### Partida (`POST /api/partidas/`)

O exemplo considera um segundo time já cadastrado com `id` 2.

```json
{
  "mandante": 1,
  "visitante": 2,
  "data_hora": "2026-12-20T16:00:00-03:00",
  "local": "Maracanã",
  "rodada": 1,
  "status": "agendada"
}
```

Resposta (`201 Created`):

```json
{
  "id": 1,
  "data_hora": "2026-12-20T16:00:00-03:00",
  "local": "Maracanã",
  "rodada": 1,
  "status": "agendada",
  "mandante": 1,
  "visitante": 2
}
```

### Gol (`POST /api/gols/`)

```json
{
  "jogador": 1,
  "partida": 1,
  "minuto": 23,
  "tipo": "normal",
  "tempo": "primeiro",
  "observacao": "Chute de fora da área"
}
```

Resposta (`201 Created`):

```json
{
  "id": 1,
  "minuto": 23,
  "tipo": "normal",
  "tempo": "primeiro",
  "observacao": "Chute de fora da área",
  "jogador": 1,
  "partida": 1
}
```

### Cartão amarelo (`POST /api/jogadores/1/cartao_amarelo/`)

1º e 2º cartão (`200 OK`):

```json
{
  "cartoes_amarelos": 1
}
```

3º cartão (`400 Bad Request`):

```json
{
  "message": "O jogador recebeu 3 cartões amarelos e está suspenso."
}
```

Jogador já suspenso (`400 Bad Request`):

```json
{
  "error": "O jogador está suspenso e não pode receber mais cartões amarelos."
}
```

### Resumo (`GET /api/jogadores/resumo/`)

```json
{
  "total": 2,
  "media_gols": 3.5,
  "total_gols": 2,
  "por_posicao": [
    { "posicao": "atacante", "qtd": 1 },
    { "posicao": "zagueiro", "qtd": 1 }
  ]
}
```

### Validações

| Campo | Regra | Mensagem |
| :--- | :--- | :--- |
| `Jogador.nome` | Pelo menos 2 caracteres | O nome do jogador deve ter pelo menos 2 caracteres. |
| `Jogador.numero_camisa` | Entre 1 e 99 | O número da camisa deve estar entre 1 e 99. |
| `Jogador.gols` | Não pode ser negativo | O número de gols não pode ser negativo. |
| `time`, `mandante`, `visitante`, `jogador`, `partida` | O `id` informado precisa existir | Exemplo: O time informado não existe. |

### Erros

Time inexistente no cadastro de jogador (`400 Bad Request`):

```json
{
  "time": ["O time informado não existe."]
}
```

Número de camisa fora do intervalo (`400 Bad Request`):

```json
{
  "numero_camisa": ["O número da camisa deve estar entre 1 e 99."]
}
```

Jogador inexistente (`404 Not Found`):

```json
{
  "detail": "No Jogador matches the given query."
}
```

---

## 🧪 Prints dos Testes (Thunder Client)

### 1. Listar Jogadores (`GET /api/jogadores/`)
![Listar Jogadores](fotos/listar_jogadores.jpeg)

### 2. Cadastrar Jogador (`POST /api/jogadores/`)
![Cadastrar Jogador](fotos/cadastrar_jogador.jpeg)

### 3. Erro de Validação (`POST /api/jogadores/`)
![Erro de Validação](fotos/erro_validacao.jpeg)

### 4. ID Inexistente (`GET /api/jogadores/{id}/`)
![ID Inexistente](fotos/id_inexistente.jpeg)

---

## Estrutura do Projeto

```
campeonato-futebol-trilhas/
├── config/              # Projeto Django (settings, urls, wsgi, asgi)
├── jogadores/           # App principal
│   ├── migrations/
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── serializers.py
│   ├── urls.py
│   └── views.py
├── docs/                # Diagrama ER e tabela das entidades
├── fotos/               # Prints dos testes e do DBeaver
├── .env.example
├── docker-compose.yml
├── .gitignore
├── evidencias_qa.md     # Evidências dos testes
├── instrucao.md         # Enunciado do projeto
├── manage.py
├── plano_testes.md      # Plano de testes
├── requirements.txt
└── README.md
```
