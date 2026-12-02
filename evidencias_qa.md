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
