## Diagrama ER

```mermaid
erDiagram
    TIME ||--o{ JOGADOR : "jogadores"
    TIME ||--o{ PARTIDA : "partidas_mandante"
    TIME ||--o{ PARTIDA : "partidas_visitante"
    JOGADOR ||--o{ GOL : "gols_marcados"
    PARTIDA ||--o{ GOL : "gols"

    TIME {
        int id PK
        string nome UK
        string cidade
        int fundacao_ano
        string cor_principal
    }
    JOGADOR {
        int id PK
        string nome
        int time_id FK
        string posicao
        int numero_camisa
        int gols
        int cartoes_amarelos
        boolean suspenso
        datetime criado_em
    }
    PARTIDA {
        int id PK
        datetime data_hora
        string local
        int rodada
        string status
        int mandante_id FK
        int visitante_id FK
    }
    GOL {
        int id PK
        int minuto
        string tipo
        string tempo
        string observacao
        int jogador_id FK
        int partida_id FK
    }
```

## Entidades

| Entidade | Campos próprios | Observações |
|---|---|---|
| Time | nome (único), cidade, fundacao_ano, cor_principal | Ordenado por nome |
| Jogador | nome, posicao, numero_camisa, gols, cartoes_amarelos, suspenso, criado_em | O campo `gols` é um número guardado no próprio jogador, independente da tabela Gol |
| Partida | data_hora, local, rodada, status (agendada, finalizada) | Única por (mandante, visitante, rodada). Ordenada da mais recente para a mais antiga |
| Gol | minuto, tipo (normal, penalti, falta, contra), tempo (primeiro, segundo), observacao (opcional) | Ordenado por partida e minuto |

## Relacionamentos e `on_delete`

| Relação | Tipo | on_delete | related_name | Motivo |
|---|---|---|---|---|
| Jogador.time → Time | N:1 | PROTECT | `jogadores` | Um time que tem jogadores não pode ser apagado. Evita deixar jogadores sem time ou apagá-los por engano |
| Partida.mandante → Time | N:1 | PROTECT | `partidas_mandante` | Um time que já jogou tem histórico de partidas que não pode sumir |
| Partida.visitante → Time | N:1 | PROTECT | `partidas_visitante` | Mesmo motivo do mandante. O `related_name` é diferente porque as duas FKs apontam para o mesmo model |
| Gol.jogador → Jogador | N:1 | PROTECT | `gols_marcados` | Quem marcou gol tem histórico que não pode sumir. Apagar o jogador alteraria a artilharia. O nome não pode ser `gols`, porque Jogador já tem um campo com esse nome |
| Gol.partida → Partida | N:1 | CASCADE | `gols` | O gol só existe dentro da partida. Se a partida for apagada, seus gols são apagados junto |