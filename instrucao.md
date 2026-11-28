Projeto Final BackEnd - Parte 1
Projeto Desafio de Django
1. Apresentação
Cada grupo vai construir uma API REST com Django e Django REST Framework (DRF) para resolver o problema de um tema real (biblioteca, clínica, delivery, etc.).

2. Organização dos grupos
A turma tem 210 alunos, divididos em 42 grupos de 5.
O número do grupo define o tema (Seção 6). O grupo 07 faz o tema 07.
Não é permitido trocar de tema.
Papéis sugeridos
Líder / Integrador: organiza as tarefas, revisa e faz o merge no Git.
Modelagem: models, migrations e admin.
API: serializers, views e rotas.
Qualidade: testa todos os endpoints, valida status codes e erros.
Documentação: README, exemplos de requisição e apresentação.
O líder é o responsável por enviar a entrega na plataforma (Seção 4.2).
Apenas 1 integrante apresenta pelo grupo, em formato de code review. O grupo escolhe quem apresenta e informa o professor antes da apresentação.
Todos devem entender o projeto inteiro, porque quem apresenta recebe perguntas sobre qualquer parte do código.

3. Regras gerais
Linguagem: Python 3 com Django e Django REST Framework.
Código no GitHub (repositório do grupo, com todos os integrantes tendo commits).
Use ambiente virtual (venv). Não suba a pasta venv nem o db.sqlite3 para o repositório.
Nomes de models, campos e rotas em português, sem acento, no padrão do tema.
Código organizado e sem copiar projetos prontos. Uso de IA é permitido para tirar dúvidas, mas o grupo deve saber explicar cada linha.
Cada integrante precisa ter pelo menos 3 commits com mensagens claras.
4. Entrega 1: API com CRUD e verbos HTTP
4.1 Requisitos obrigatórios
Projeto e estrutura
[ ] Projeto Django chamado config e um app com o nome do recurso principal (veja o tema).
[ ] rest_framework e o app registrados em INSTALLED_APPS.
[ ] LANGUAGE_CODE = "pt-br" e TIME_ZONE = "America/Sao_Paulo".
[ ] Rotas da API com o prefixo /api/.
[ ] Arquivo requirements.txt atualizado.
[ ] .gitignore com venv/, __pycache__/, db.sqlite3.
Model principal
[ ] Model com pelo menos 6 campos (use a lista do tema), incluindo:
ao menos 1 CharField
ao menos 1 número (IntegerField, DecimalField ou FloatField)
ao menos 1 BooleanField ou campo com choices (status)
ao menos 1 data (DateField ou DateTimeField, podendo ser auto_now_add)
[ ] Método __str__ e class Meta com ordering.
[ ] Migrations criadas e aplicadas.
Serializer
[ ] ModelSerializer com fields explícitos (não use "__all__").
[ ] read_only_fields para id e campos automáticos.
[ ] Pelo menos 2 validações (as sugeridas no tema), com mensagens em português.
CRUD com todos os verbos
GET /api/<recurso>/: listar. Status de sucesso: 200.
POST /api/<recurso>/: criar. Status de sucesso: 201.
GET /api/<recurso>/<id>/: detalhar. Status de sucesso: 200.
PUT /api/<recurso>/<id>/: substituir. Status de sucesso: 200.
PATCH /api/<recurso>/<id>/: alterar parcialmente. Status de sucesso: 200.
DELETE /api/<recurso>/<id>/: remover. Status de sucesso: 204.
[ ] Implementar de duas formas:
Rota principal com ModelViewSet e DefaultRouter.
Uma rota auxiliar (por exemplo /api/<recurso>/resumo/) escrita com @api_view ou APIView, para mostrar que o grupo domina os dois estilos.
[ ] Erros corretos: 400 para dados inválidos, 404 para id inexistente, 405 para verbo não permitido.
Filtro e ação extra
[ ] Filtro por query string na listagem (veja o tema). Exemplo: GET /api/livros/?disponivel=true.
[ ] Uma ação extra com @action e uma regra de negócio (veja o tema). Se a regra for violada, devolver 400 ou 409 com mensagem clara.
Admin
[ ] Model registrado com list_display, list_filter e search_fields.
[ ] Superusuário criado para teste (não coloque a senha no README).
Documentação (README.md)
[ ] Nome do tema e do grupo, com os integrantes.
[ ] Descrição do problema (2 a 5 linhas).
[ ] Como instalar e rodar (passo a passo com os comandos).
[ ] Tabela de endpoints com verbo, rota, descrição e status.
[ ] Um exemplo de requisição e resposta (JSON) para cada verbo.
[ ] Prints ou coleção de testes (Postman/Insomnia/Thunder Client).
4.2 O que entregar (Entrega 1)
Como entregar: a entrega é feita via GitHub. O líder do grupo envia o link do repositório na plataforma dentro do prazo. Apenas o líder faz o envio, e um envio por grupo.

Link do repositório GitHub, enviado pelo líder na plataforma.
README.md completo no repositório.
Coleção de requisições exportada no repositório (opcional, vale ponto extra).
O repositório precisa estar acessível ao professor (público, ou privado com o professor adicionado como colaborador).
O que estiver no repositório até o prazo é o que será avaliado. Commits depois do prazo não valem.
Apresentação: code review ao vivo, feito por 1 integrante do grupo.

5 minutos de apresentação.
5 minutos de perguntas do professor.
4.3 Roteiro da apresentação (code review)
Quem apresenta mostra o código no editor ou no GitHub e explica o que cada parte faz e por que foi escrita assim. Sugestão de divisão dos 5 minutos:

Contexto do tema e estrutura de pastas (1 min).
Model e serializer com as validações (1 min).
Views e rotas: ModelViewSet, a rota auxiliar e o mapeamento dos verbos (1 min 30 s).
Filtro e ação extra com a regra de negócio, mostrando funcionando, incluindo um erro 400 e um 404 (1 min 30 s).
Perguntas (5 minutos): o professor pode perguntar sobre qualquer arquivo do projeto, como "por que PUT e PATCH se comportam diferente?" ou "onde esse status 404 é gerado?". Quem apresenta responde sozinho.

Dicas:

Deixe a API rodando e as requisições de teste prontas antes de começar.
Ensaie com cronômetro. Ao passar de 5 minutos, a apresentação é interrompida.
O grupo todo deve revisar o código juntos antes, para que quem apresentar saiba explicar todas as partes.
4.4 Critérios de avaliação (10 pontos)
Estrutura do projeto, app e configuração: 1,0 ponto
Model e migrations: 1,5 ponto
Serializer e validações: 1,5 ponto
CRUD completo com os 6 verbos/rotas e status codes corretos: 2,5 pontos
Filtro e ação extra com regra de negócio: 1,5 ponto
README e organização no Git (commits de todos): 1,0 ponto
Apresentação (code review) e respostas às perguntas: 1,0 ponto
Total: 10,0 pontos
Pontos extras (até +1,0): paginação, busca com ?search=, ordenação com ?ordering=, testes automatizados com python manage.py test.

Descontos: projeto que não roda (-3,0), cópia entre grupos (nota zero para os grupos envolvidos), integrante sem commits (nota individual reduzida).

Grupos: https://docs.google.com/spreadsheets/d/1l27NO-9qXE4VmrzKxkzCScXqnMiLTuJ2cvWadGo27Vo/edit?usp=sharing

Instruções de Submissão
Como entregar: a entrega é feita via GitHub. O líder do grupo envia o link do repositório na plataforma dentro do prazo. Apenas o líder faz o envio, e um envio por grupo.

Link do repositório GitHub, enviado pelo líder na plataforma.
README.md completo no repositório.
Coleção de requisições exportada no repositório (opcional, vale ponto extra).
O repositório precisa estar acessível ao professor (público, ou privado com o professor adicionado como colaborador).
O que estiver no repositório até o prazo é o que será avaliado. Commits depois do prazo não valem.