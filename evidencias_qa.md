# Evidências de Execução — QA da API

## Ambiente e Ferramentas
- **Servidor:** Django REST Framework ('http://127.0.0.1:8000')
- **Cliente de Teste:** Requisições HTTP via Python ('urllib.request') no PowerShell
- **Estado da Base após Testes:** Limpa (registros de teste removidos ao final da validação)

## Resultados Obtidos por Cenário

| Cenário | Endpoint | Método | Entrada / Condição | Status Esperado | Status Obtido | Resultado |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Cadastro válido | '/api/jogadores/' | 'POST' | JSON válido ('nome','time', 'posicao', 'numero_camisa', 'gols') | '201' | '201' | Aprovado |
| Listagem geral | '/api/jogadores/' | 'GET' | Sem filtros | '200' | '200' | Aprovado |
| Filtros de busca | '/api/jogadores/' | 'GET' | '?posicao=', '?nome=', '?time=', '?gols=' | '200' | '200' | Aprovado |
| Resumo geral | '/api/jogadores/resumo/' | 'GET' | Consulta agregada | '200' | '200' | Aprovado |
| Atualização parcial | '/api/jogadores/{id}/' | 'PATCH' | Alteração de campos válidos | '200' | '200' | Aprovado |
| Remoção de registro | '/api/jogadores/{id}/' | 'DELETE' | ID existente | '204' | '204' | Aprovado |
| Camisa inválida | '/api/jogadores/' | 'POST' | 'numero_camisa' < 1 ou > 99 | '400' | '400' | Aprovado |
| Gols negativos | '/api/jogadores/' | 'POST' | 'gols: -1' | '400' | '400' | Aprovado |
| Posição inválida | '/api/jogadores/' | 'POST' | Valor fora das opções permitidas | '400' | '400' | Aprovado |
| 1.º e 2.º cartão amarelo | '/api/jogadores/{id}/cartao_amarelo/' | 'POST' | Jogador ativo (0 ou 1 cartão) | '200' | '200' | Aprovado |
| 3.º cartão (suspensão) | '/api/jogadores/{id}/cartao_amarelo/' | 'POST' | Jogador com 2 cartões amarelos | '400' | '400' | Aprovado |
| Cartão já suspenso | '/api/jogadores/{id}/cartao_amarelo/' | 'POST' | Jogador com estado suspenso | '400' | '400' | Aprovado |
| ID inexistente | '/api/jogadores/999/' | 'GET' | ID não cadastrado na base | '404' | '404' | Aprovado |
## Entrega 2 — Testes Manuais no Servidor Real (Relações, Filtros e Integridade 409)

### Resultados Obtidos por Cenário

| Cenário | Endpoint | Método | Entrada / Condição | Status Esperado | Status Obtido | Resultado |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| Cadastro de times vinculados | `/api/times/` | `POST` | `QA Santos` (`id: 3`) e `QA Palmeiras` (`id: 4`) | `201` | `201` | Aprovado |
| Cadastro de jogador com FK | `/api/jogadores/` | `POST` | `QA Neymar` vinculado ao `time: 3` | `201` | `201` | Aprovado |
| Agendamento de partida | `/api/partidas/` | `POST` | `mandante: 3`, `visitante: 4` (`Vila Belmiro`) | `201` | `201` | Aprovado |
| Registro de gol vinculado | `/api/gols/` | `POST` | `jogador: 2`, `partida: 2`, `minuto: 23`, `tempo: primeiro` | `201` | `201` | Aprovado |
| Chave estrangeira inexistente | `/api/jogadores/` | `POST` | `QA Fantasma` com `time: 999999` | `400` | `400` | Aprovado |
| Filtro por time com elenco | `/api/jogadores/?time=3` | `GET` | Consulta filtrada pelo ID do time mandante | `200` | `200` | Aprovado |
| Filtro por time sem elenco | `/api/jogadores/?time=4` | `GET` | Consulta filtrada por time sem jogadores (`[]`) | `200` | `200` | Aprovado |
| Bloqueio de exclusão de time em uso | `/api/times/3/` | `DELETE` | Time vinculado a jogador/partida (`PROTECT`) | `409` | `409` | Aprovado |
| Bloqueio de exclusão de jogador em uso | `/api/jogadores/2/` | `DELETE` | Jogador vinculado a gol (`PROTECT`) | `409` | `409` | Aprovado |
| Exclusão em ordem de dependência | `/api/gols/`, `/jogadores/`, `/partidas/`, `/times/` | `DELETE` | Remoção sequencial dos vínculos (`gol -> jogador -> partida -> times`) | `204` | `204` | Aprovado |
| Filtro com parâmetro não numérico (`time`) | `/api/jogadores/?time=abc` | `GET` | Texto `abc` no filtro numérico `time` | `400` | `500` | **Bug Encontrado** |
| Filtro com parâmetro não numérico (`gols`) | `/api/jogadores/?gols=abc` | `GET` | Texto `abc` no filtro numérico `gols` | `400` | `500` | **Bug Encontrado** |

### Evidências e Bugs Registrados na Entrega 2

* **Validação de FK (`POST /api/jogadores/` com `time: 999999`):** Retornou `400 Bad Request` com `{"time":["O time informado não existe."]}`.
* **Integridade Referencial (`DELETE /api/times/3/` e `DELETE /api/jogadores/2/`):** Retornou `409 Conflict` com `{"detail":"Não é possível excluir este registro porque existem registros relacionados."}`. Após excluir os registros dependentes na ordem correta, todas as remoções retornaram `204 No Content`.
* **Bug 01 — Erro interno ao filtrar por texto em campo numérico (`GET /api/jogadores/?time=abc` e `?gols=abc`):** A API retornou `500 Internal Server Error` (página de traceback HTML do Django em `JogadoresViewSet.dispatch`) por falta de tratamento de `ValueError` na conversão para inteiro, quando o esperado seria o erro `400 Bad Request`.
* **Bug 02 — Duplicidade de gol permitida (`POST /api/gols/`):** Ao reenviar o mesmo payload de gol (`jogador: 2`, `partida: 2`, `minuto: 23`, `tempo: "primeiro"`), a API criou um segundo registro (`id: 3`) com status `201 Created` sem bloquear o lançamento duplicado.
* **Limpeza da Base:** Após executar o script de limpeza de registros `QA`, a consulta `GET /api/times/` retornou `200 OK` com `[]` (**Base limpa**).
