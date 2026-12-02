# Plano de Testes da API — Jogadores

## 1. Fluxo Normal (CRUD e Ações)
- [x] Cadastrar jogador ('POST /api/jogadores/' -> '201 Created')
- [x] Listar jogadores ('GET /api/jogadores/' -> '200 OK')
- [x] Filtrar jogadores por nome, time, posição e gols ('GET /api/jogadores/?..'. -> '200 OK')
- [x] Consultar resumo estatístico ('GET /api/jogadores/resumo/' -> '200 OK')
- [x] Atualizar dados do jogador ('PATCH /api/jogadores/{id}/' -> '200 OK')
- [x] Remover jogador ('DELETE /api/jogadores/{id}/' -> '204 No Content')
- [x] Ação Extra — Aplicar cartão amarelo ('POST /api/jogadores/{id}/cartao_amarelo/' -> '200 OK')

## 2. Testes de Validação e Regras de Negócio
- [x] Posição inválida no cadastro ('400 Bad Request')
- [x] Número da camisa fora do intervalo '1..99' ('400 Bad Request')
- [x] Quantidade de gols negativa ('400 Bad Request')
- [x] Acúmulo de 3 cartões amarelos gera suspensão automática ('400 Bad Request')
- [x] Bloqueio de novo cartão amarelo quando o jogador já está suspenso ('400 Bad Request')
- [x] Consulta/operação em ID inexistente ('GET /api/jogadores/999/' -> '404 Not Found')

