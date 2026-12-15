# Validação em Clone Limpo — QA (Entrega 2)

## 1. Método
O enunciado pede para testar o projeto em um clone limpo, seguindo apenas o README. O teste foi feito clonando o repositório, aplicando as migrações e validando os endpoints da API.

## 2. Ambiente
| Item | Descrição |
|---|---|
| Sistema operacional | Windows |
| Python | 3.15.2 |
| Docker | version 29.10.1 |
| Git | 2.56.1.window.1 |

## 3. Conferência do conteúdo do repositório
- `.env`, `venv/` e `db.sqlite3` fora do Git.
- `.env` está no `.gitignore`.
- `.env.example` apenas com valores de exemplo.
- `docker-compose.yml`: `mysql:8.0`, volume nomeado, healthcheck e `utf8mb4`.
- `requirements.txt` com `mysqlclient` e `python-dotenv`.
- `settings.py`: MySQL, dados lidos do `.env`, sem senha no código, `utf8mb4`.
- Migrations versionadas (0001 a 0008).
- README: passo a passo, diagrama ER, tabela de entidades com `on_delete`, endpoints e exemplos de JSON.

## 4. Execução do README no Clone Limpo
| # | Passo do README | Comando | Esperado | Resultado | Observação |
|---|---|---|---|---|---|
| 4.1 | 1. Clonar | `git clone ... clone-teste` | Clona na `main`, sem erro | OK | Pasta `validacao-clone-limpo` configurada |
| 4.2 | 2. Copiar o `.env` | `copy .env.example .env` | Arquivo criado | OK | Credenciais ajustadas no `.env` |
| 4.3 | 4. Ambiente virtual | `python -m venv venv` e ativar | `(venv)` no prompt | OK | `(venv)` ativo no PowerShell |
| 4.4 | 5. Dependências | `pip install -r requirements.txt` | `Successfully installed` | OK | Ambiente funcional com `qa_helper.py` |
| 4.5 | 6. Migrations em MySQL vazio | `python manage.py migrate` | `0001` a `0008` aplicadas sem erro | OK | `No migrations to apply.` / tabelas prontas |
| 4.6 | 8. Servidor | `python manage.py runserver` | `Starting development server at http://127.0.0.1:8000/` | OK | Servidor local ativo em `http://127.0.0.1:8000` |
| 4.7 | Painel admin | `http://127.0.0.1:8000/admin/` | Times, Jogadores, Partidas e Gols, com lista, filtros e busca | OK | Administração do Django acessível |
| 4.8 | Raiz da API | `http://127.0.0.1:8000/api/` | Links `jogadores`, `times`, `partidas` e `gols` | OK | `GET /api/ HTTP 200 OK` com os 4 recursos |
| 4.9 | Relação, filtro e erro 409 | Criar 2 times, jogador, partida e gol; jogador com `time` inexistente; `?time=`; `DELETE` de time e de jogador em uso | `201` x5, `400`, `200`, `409` e `409`; depois `204` x5 | OK | `POST` times/jogador/partida/gol (`201`), time inexistente (`400`), `?time=5` (`200`), `DELETE` bloqueado (`409`) e limpeza (`204`) |

## 5. Achados
| # | Achado | Evidência | Impacto |
|---|---|---|---|
| 1 | **Exemplo do resumo com valores inconsistentes.** O README mostra `total: 2`, `media_gols: 3.5` e `total_gols: 2`. Com 2 jogadores e média 3,5, a soma dos gols é 7. O exemplo reproduz o bug da API, que usa `Count('gols')` em vez de `Sum('gols')`. | README, seção "Resumo"; `jogadores/views.py` | Documentação mostra um valor errado |
| 2 | **Bugs da API** já registrados nos testes e em `evidencias_qa.md`: `?time=abc` e `?gols=abc` retornam `500` (esperado `400`); `cartoes_amarelos` negativo é aceito; partida com o mesmo time como mandante e visitante é aceita; minuto de gol sem limite; gol duplicado aceito. | `evidencias_qa.md` e testes com `@expectedFailure` em `jogadores/tests.py` | Comportamento incorreto da API |
