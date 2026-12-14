"""
Testes automatizados da API (Entrega 2) - papel de Qualidade.

Como rodar:
    python manage.py test

Convencoes deste arquivo:
- Cada teste tem um codigo (CT-xx) no nome, o mesmo usado no evidencias_qa.md.
- Os testes marcados com @expectedFailure descrevem o comportamento CORRETO,
  mas hoje a API ainda nao faz isso (bug encontrado pelo QA). Eles aparecem
  como "expected failures" e nao deixam a suite vermelha. Quando o responsavel
  pela API corrigir o bug, o teste passa a dar "unexpected success": basta
  remover o decorador @expectedFailure daquele teste.
"""
from unittest import expectedFailure

from django.core.management import call_command
from django.test import TestCase
from rest_framework.test import APITestCase

from .models import Gol, Jogador, Partida, Time


class BaseAPITestCase(APITestCase):
    """Funcoes auxiliares para criar dados direto no banco (sem usar a API)."""

    def setUp(self):
        # Se a view quebrar (erro 500), queremos receber o status 500
        # e nao uma excecao no meio do teste.
        self.client.raise_request_exception = False

    def criar_time(self, nome="Santos", **extra):
        dados = {"nome": nome, "cidade": "Santos", "fundacao_ano": 1912, "cor_principal": "Branco"}
        dados.update(extra)
        return Time.objects.create(**dados)

    def criar_jogador(self, time=None, **extra):
        dados = {
            "nome": "Neymar",
            "time": time or self.criar_time(nome=f"Time {Time.objects.count() + 1}"),
            "posicao": "atacante",
            "numero_camisa": 10,
        }
        dados.update(extra)
        return Jogador.objects.create(**dados)

    def criar_partida(self, mandante=None, visitante=None, **extra):
        dados = {
            "data_hora": "2026-12-20T16:00:00-03:00",
            "local": "Vila Belmiro",
            "rodada": 1,
            "mandante": mandante or self.criar_time(nome=f"Mandante {Time.objects.count() + 1}"),
            "visitante": visitante or self.criar_time(nome=f"Visitante {Time.objects.count() + 1}"),
        }
        dados.update(extra)
        return Partida.objects.create(**dados)

    def criar_gol(self, jogador=None, partida=None, **extra):
        dados = {
            "minuto": 10,
            "tipo": "normal",
            "tempo": "primeiro",
            "jogador": jogador or self.criar_jogador(),
            "partida": partida or self.criar_partida(),
        }
        dados.update(extra)
        return Gol.objects.create(**dados)


# ---------------------------------------------------------------------------
# Banco e migrations
# ---------------------------------------------------------------------------
class MigrationsTests(TestCase):
    def test_ct_001_nao_ha_migrations_pendentes(self):
        """makemigrations --check nao pode acusar mudancas pendentes."""
        try:
            call_command("makemigrations", check=True, dry_run=True, verbosity=0)
        except SystemExit:
            self.fail("Existem mudancas nos models sem migration. Rode makemigrations.")


# ---------------------------------------------------------------------------
# TIME
# ---------------------------------------------------------------------------
class TimeAPITests(BaseAPITestCase):
    URL = "/api/times/"

    def corpo(self, **extra):
        dados = {"nome": "Santos", "cidade": "Santos", "fundacao_ano": 1912, "cor_principal": "Branco"}
        dados.update(extra)
        return dados

    def test_ct_010_cadastro_valido(self):
        r = self.client.post(self.URL, self.corpo(), format="json")
        self.assertEqual(r.status_code, 201)
        self.assertIn("id", r.data)
        self.assertEqual(r.data["nome"], "Santos")

    def test_ct_011_nome_duplicado(self):
        self.criar_time(nome="Santos")
        r = self.client.post(self.URL, self.corpo(nome="Santos"), format="json")
        self.assertEqual(r.status_code, 400)
        self.assertIn("nome", r.data)

    def test_ct_012_campo_obrigatorio_ausente(self):
        dados = self.corpo()
        del dados["cidade"]
        r = self.client.post(self.URL, dados, format="json")
        self.assertEqual(r.status_code, 400)
        self.assertIn("cidade", r.data)

    def test_ct_013_ano_de_fundacao_negativo(self):
        r = self.client.post(self.URL, self.corpo(fundacao_ano=-1), format="json")
        self.assertEqual(r.status_code, 400)

    def test_ct_014_listagem(self):
        self.criar_time(nome="Santos")
        self.criar_time(nome="Palmeiras")
        r = self.client.get(self.URL)
        self.assertEqual(r.status_code, 200)
        self.assertEqual(len(r.data), 2)

    def test_ct_015_detalhe_existente(self):
        time = self.criar_time()
        r = self.client.get(f"{self.URL}{time.id}/")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.data["id"], time.id)

    def test_ct_016_detalhe_inexistente(self):
        self.assertEqual(self.client.get(f"{self.URL}999999/").status_code, 404)

    def test_ct_017_put_completo(self):
        time = self.criar_time()
        r = self.client.put(f"{self.URL}{time.id}/", self.corpo(cidade="Sao Paulo"), format="json")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.data["cidade"], "Sao Paulo")

    def test_ct_018_put_incompleto(self):
        time = self.criar_time()
        r = self.client.put(f"{self.URL}{time.id}/", {"cidade": "Sao Paulo"}, format="json")
        self.assertEqual(r.status_code, 400)

    def test_ct_019_patch_valido(self):
        time = self.criar_time()
        r = self.client.patch(f"{self.URL}{time.id}/", {"cor_principal": "Preto"}, format="json")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.data["cor_principal"], "Preto")

    def test_ct_020_put_e_patch_em_id_inexistente(self):
        self.assertEqual(self.client.put(f"{self.URL}999999/", self.corpo(), format="json").status_code, 404)
        self.assertEqual(self.client.patch(f"{self.URL}999999/", {"cidade": "X"}, format="json").status_code, 404)

    def test_ct_021_delete_time_sem_vinculos(self):
        time = self.criar_time()
        r = self.client.delete(f"{self.URL}{time.id}/")
        self.assertEqual(r.status_code, 204)
        self.assertFalse(Time.objects.filter(id=time.id).exists())

    def test_ct_022_delete_id_inexistente(self):
        self.assertEqual(self.client.delete(f"{self.URL}999999/").status_code, 404)

    def test_ct_023_delete_time_com_jogadores_retorna_409(self):
        jogador = self.criar_jogador()
        r = self.client.delete(f"{self.URL}{jogador.time_id}/")
        self.assertEqual(r.status_code, 409)
        self.assertIn("detail", r.data)
        self.assertTrue(Time.objects.filter(id=jogador.time_id).exists())

    def test_ct_024_delete_time_com_partida_retorna_409(self):
        partida = self.criar_partida()
        for time_id in (partida.mandante_id, partida.visitante_id):
            r = self.client.delete(f"{self.URL}{time_id}/")
            self.assertEqual(r.status_code, 409)

    def test_ct_025_delete_time_depois_de_apagar_os_jogadores(self):
        jogador = self.criar_jogador()
        time_id = jogador.time_id
        self.assertEqual(self.client.delete(f"{self.URL}{time_id}/").status_code, 409)
        self.assertEqual(self.client.delete(f"/api/jogadores/{jogador.id}/").status_code, 204)
        self.assertEqual(self.client.delete(f"{self.URL}{time_id}/").status_code, 204)

    def test_ct_026_metodo_nao_permitido_na_lista(self):
        self.assertEqual(self.client.delete(self.URL).status_code, 405)
        self.assertEqual(self.client.put(self.URL, self.corpo(), format="json").status_code, 405)


# ---------------------------------------------------------------------------
# JOGADOR (recurso principal, agora com chave estrangeira para Time)
# ---------------------------------------------------------------------------
class JogadorAPITests(BaseAPITestCase):
    URL = "/api/jogadores/"

    def corpo(self, time_obj, **extra):
        dados = {"nome": "Neymar", "time": time_obj.id, "posicao": "atacante", "numero_camisa": 10, "gols": 0}
        dados.update(extra)
        return dados

    # ----- cadastro -----
    def test_ct_030_cadastro_valido_devolve_fk_como_id(self):
        time = self.criar_time()
        r = self.client.post(self.URL, self.corpo(time), format="json")
        self.assertEqual(r.status_code, 201)
        self.assertEqual(r.data["time"], time.id)

    def test_ct_031_cadastro_so_com_obrigatorios(self):
        time = self.criar_time()
        dados = {"nome": "Casemiro", "time": time.id, "posicao": "meia", "numero_camisa": 18}
        r = self.client.post(self.URL, dados, format="json")
        self.assertEqual(r.status_code, 201)
        self.assertEqual(r.data["gols"], 0)
        self.assertEqual(r.data["cartoes_amarelos"], 0)
        self.assertFalse(r.data["suspenso"])

    def test_ct_032_time_inexistente_devolve_400_com_mensagem(self):
        r = self.client.post(self.URL, self.corpo(Time(id=999999)), format="json")
        self.assertEqual(r.status_code, 400)
        self.assertIn("time", r.data)
        self.assertIn("não existe", str(r.data["time"][0]))

    def test_ct_033_time_nao_numerico(self):
        time = self.criar_time()
        r = self.client.post(self.URL, self.corpo(time, time="abc"), format="json")
        self.assertEqual(r.status_code, 400)
        self.assertIn("time", r.data)

    def test_ct_034_time_enviado_como_nome_texto(self):
        """Na Entrega 1 o time era texto. Agora tem que ser o id."""
        self.criar_time(nome="Santos")
        time = self.criar_time(nome="Outro")
        r = self.client.post(self.URL, self.corpo(time, time="Santos"), format="json")
        self.assertEqual(r.status_code, 400)

    def test_ct_035_time_ausente(self):
        time = self.criar_time()
        dados = self.corpo(time)
        del dados["time"]
        r = self.client.post(self.URL, dados, format="json")
        self.assertEqual(r.status_code, 400)
        self.assertIn("time", r.data)

    def test_ct_036_nome_curto(self):
        r = self.client.post(self.URL, self.corpo(self.criar_time(), nome="A"), format="json")
        self.assertEqual(r.status_code, 400)

    def test_ct_037_nome_so_com_espacos(self):
        r = self.client.post(self.URL, self.corpo(self.criar_time(), nome="   "), format="json")
        self.assertEqual(r.status_code, 400)

    def test_ct_038_posicao_invalida(self):
        r = self.client.post(self.URL, self.corpo(self.criar_time(), posicao="lateral"), format="json")
        self.assertEqual(r.status_code, 400)

    def test_ct_039_camisa_fora_do_limite(self):
        time = self.criar_time()
        for numero in (0, 100, -5):
            with self.subTest(numero=numero):
                r = self.client.post(self.URL, self.corpo(time, numero_camisa=numero), format="json")
                self.assertEqual(r.status_code, 400)

    def test_ct_040_camisa_nos_limites_validos(self):
        time = self.criar_time()
        for numero in (1, 99):
            with self.subTest(numero=numero):
                r = self.client.post(self.URL, self.corpo(time, numero_camisa=numero), format="json")
                self.assertEqual(r.status_code, 201)

    def test_ct_041_camisa_nao_numerica(self):
        r = self.client.post(self.URL, self.corpo(self.criar_time(), numero_camisa="abc"), format="json")
        self.assertEqual(r.status_code, 400)

    def test_ct_042_gols_negativo(self):
        r = self.client.post(self.URL, self.corpo(self.criar_time(), gols=-1), format="json")
        self.assertEqual(r.status_code, 400)

    def test_ct_043_camisa_repetida_no_mesmo_time_e_aceita(self):
        """Observacao: o sistema nao proibe camisa repetida no mesmo time."""
        time = self.criar_time()
        self.assertEqual(self.client.post(self.URL, self.corpo(time, nome="Dup Um", numero_camisa=5), format="json").status_code, 201)
        self.assertEqual(self.client.post(self.URL, self.corpo(time, nome="Dup Dois", numero_camisa=5), format="json").status_code, 201)

    # ----- leitura -----
    def test_ct_044_listagem_e_detalhe(self):
        jogador = self.criar_jogador()
        self.assertEqual(self.client.get(self.URL).status_code, 200)
        r = self.client.get(f"{self.URL}{jogador.id}/")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.data["time"], jogador.time_id)

    def test_ct_045_detalhe_inexistente(self):
        self.assertEqual(self.client.get(f"{self.URL}999999/").status_code, 404)

    # ----- filtros -----
    def test_ct_046_filtro_por_time(self):
        santos = self.criar_time(nome="Santos")
        palmeiras = self.criar_time(nome="Palmeiras")
        self.criar_jogador(time=santos, nome="Jogador Santos")
        self.criar_jogador(time=palmeiras, nome="Jogador Palmeiras")
        r = self.client.get(f"{self.URL}?time={santos.id}")
        self.assertEqual(r.status_code, 200)
        self.assertEqual([j["nome"] for j in r.data], ["Jogador Santos"])

    def test_ct_047_filtro_por_time_sem_jogadores(self):
        time = self.criar_time()
        r = self.client.get(f"{self.URL}?time={time.id}")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.data, [])

    def test_ct_048_filtro_por_time_inexistente(self):
        self.criar_jogador()
        r = self.client.get(f"{self.URL}?time=999999")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.data, [])

    def test_ct_049_filtro_por_time_vazio_ignora_o_filtro(self):
        self.criar_jogador()
        r = self.client.get(f"{self.URL}?time=")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(len(r.data), 1)

    @expectedFailure
    def test_ct_050_filtro_por_time_nao_numerico_deveria_dar_400(self):
        """BUG: ?time=abc vai direto para o filtro e a API responde 500."""
        self.criar_jogador()
        r = self.client.get(f"{self.URL}?time=abc")
        self.assertEqual(r.status_code, 400)

    def test_ct_051_filtro_por_nome_posicao_e_gols(self):
        time = self.criar_time()
        self.criar_jogador(time=time, nome="Neymar Junior", posicao="atacante", gols=5, numero_camisa=10)
        self.criar_jogador(time=time, nome="Casemiro", posicao="meia", gols=1, numero_camisa=18)
        self.criar_jogador(time=time, nome="Cassio", posicao="goleiro", gols=0, numero_camisa=1)

        r = self.client.get(f"{self.URL}?nome=neym")
        self.assertEqual([j["nome"] for j in r.data], ["Neymar Junior"])

        r = self.client.get(f"{self.URL}?posicao=ATACANTE")
        self.assertEqual([j["nome"] for j in r.data], ["Neymar Junior"])

        # Decisao da equipe (commit d676f52): gols devolve a quantidade EXATA.
        r = self.client.get(f"{self.URL}?gols=1")
        self.assertEqual([j["nome"] for j in r.data], ["Casemiro"])

        r = self.client.get(f"{self.URL}?posicao=atacante&gols=5")
        self.assertEqual([j["nome"] for j in r.data], ["Neymar Junior"])

    @expectedFailure
    def test_ct_052_filtro_gols_nao_numerico_deveria_dar_400(self):
        """BUG: ?gols=abc vai direto para o filtro e a API responde 500."""
        self.criar_jogador()
        r = self.client.get(f"{self.URL}?gols=abc")
        self.assertEqual(r.status_code, 400)

    # ----- PUT / PATCH -----
    def test_ct_053_put_completo(self):
        jogador = self.criar_jogador()
        r = self.client.put(f"{self.URL}{jogador.id}/", self.corpo(jogador.time, nome="Neymar Jr", gols=3), format="json")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.data["gols"], 3)

    def test_ct_054_put_incompleto(self):
        jogador = self.criar_jogador()
        r = self.client.put(f"{self.URL}{jogador.id}/", {"gols": 3}, format="json")
        self.assertEqual(r.status_code, 400)

    def test_ct_055_patch_valido(self):
        jogador = self.criar_jogador()
        r = self.client.patch(f"{self.URL}{jogador.id}/", {"gols": 4}, format="json")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.data["gols"], 4)

    def test_ct_056_patch_trocando_de_time(self):
        jogador = self.criar_jogador()
        novo_time = self.criar_time(nome="Novo Time")
        r = self.client.patch(f"{self.URL}{jogador.id}/", {"time": novo_time.id}, format="json")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.data["time"], novo_time.id)

    def test_ct_057_patch_com_time_inexistente(self):
        jogador = self.criar_jogador()
        r = self.client.patch(f"{self.URL}{jogador.id}/", {"time": 999999}, format="json")
        self.assertEqual(r.status_code, 400)
        self.assertIn("time", r.data)

    def test_ct_058_patch_invalidos(self):
        jogador = self.criar_jogador()
        for dados in ({"gols": -1}, {"numero_camisa": 100}, {"posicao": "lateral"}):
            with self.subTest(dados=dados):
                r = self.client.patch(f"{self.URL}{jogador.id}/", dados, format="json")
                self.assertEqual(r.status_code, 400)

    @expectedFailure
    def test_ct_059_patch_cartoes_negativos_deveria_dar_400(self):
        """BUG: o serializer nao valida cartoes_amarelos."""
        jogador = self.criar_jogador()
        r = self.client.patch(f"{self.URL}{jogador.id}/", {"cartoes_amarelos": -1}, format="json")
        self.assertEqual(r.status_code, 400)

    def test_ct_060_patch_nao_altera_campos_somente_leitura(self):
        jogador = self.criar_jogador()
        r = self.client.patch(f"{self.URL}{jogador.id}/", {"id": 99999, "gols": 2}, format="json")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.data["id"], jogador.id)

    def test_ct_061_put_patch_em_id_inexistente(self):
        time = self.criar_time()
        self.assertEqual(self.client.put(f"{self.URL}999999/", self.corpo(time), format="json").status_code, 404)
        self.assertEqual(self.client.patch(f"{self.URL}999999/", {"gols": 1}, format="json").status_code, 404)

    # ----- DELETE -----
    def test_ct_062_delete_jogador_sem_gols(self):
        jogador = self.criar_jogador()
        self.assertEqual(self.client.delete(f"{self.URL}{jogador.id}/").status_code, 204)

    def test_ct_063_delete_id_inexistente_devolve_404(self):
        self.assertEqual(self.client.delete(f"{self.URL}999999/").status_code, 404)

    def test_ct_064_delete_jogador_com_gol_retorna_409(self):
        gol = self.criar_gol()
        r = self.client.delete(f"{self.URL}{gol.jogador_id}/")
        self.assertEqual(r.status_code, 409)
        self.assertIn("detail", r.data)
        self.assertTrue(Jogador.objects.filter(id=gol.jogador_id).exists())

    def test_ct_065_delete_jogador_depois_de_apagar_os_gols(self):
        gol = self.criar_gol()
        jogador_id = gol.jogador_id
        self.assertEqual(self.client.delete(f"{self.URL}{jogador_id}/").status_code, 409)
        self.assertEqual(self.client.delete(f"/api/gols/{gol.id}/").status_code, 204)
        self.assertEqual(self.client.delete(f"{self.URL}{jogador_id}/").status_code, 204)

    # ----- cartao amarelo -----
    def test_ct_066_cartoes_amarelos_ate_a_suspensao(self):
        jogador = self.criar_jogador()
        url = f"{self.URL}{jogador.id}/cartao_amarelo/"

        r = self.client.post(url)
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.data["cartoes_amarelos"], 1)

        r = self.client.post(url)
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.data["cartoes_amarelos"], 2)

        # Comportamento atual (Entrega 1): o 3o cartao suspende e responde 400.
        r = self.client.post(url)
        self.assertEqual(r.status_code, 400)
        jogador.refresh_from_db()
        self.assertTrue(jogador.suspenso)
        self.assertEqual(jogador.cartoes_amarelos, 3)

    def test_ct_067_cartao_em_jogador_suspenso(self):
        jogador = self.criar_jogador(suspenso=True, cartoes_amarelos=3)
        r = self.client.post(f"{self.URL}{jogador.id}/cartao_amarelo/")
        self.assertEqual(r.status_code, 400)
        jogador.refresh_from_db()
        self.assertEqual(jogador.cartoes_amarelos, 3)

    def test_ct_068_cartao_em_id_inexistente(self):
        self.assertEqual(self.client.post(f"{self.URL}999999/cartao_amarelo/").status_code, 404)

    def test_ct_069_cartao_com_metodo_nao_permitido(self):
        jogador = self.criar_jogador()
        self.assertEqual(self.client.get(f"{self.URL}{jogador.id}/cartao_amarelo/").status_code, 405)

    # ----- resumo -----
    def test_ct_070_resumo_com_dados(self):
        time = self.criar_time()
        self.criar_jogador(time=time, nome="Atacante Um", posicao="atacante", gols=2, numero_camisa=9)
        self.criar_jogador(time=time, nome="Meia Um", posicao="meia", gols=3, numero_camisa=8)
        r = self.client.get(f"{self.URL}resumo/")
        self.assertEqual(r.status_code, 200)
        for chave in ("total", "media_gols", "total_gols", "por_posicao"):
            self.assertIn(chave, r.data)
        self.assertEqual(r.data["total"], 2)
        self.assertEqual(r.data["media_gols"], 2.5)

    @expectedFailure
    def test_ct_071_total_gols_deveria_somar_os_gols(self):
        """BUG: a view usa Count('gols') (conta jogadores) em vez de Sum('gols')."""
        time = self.criar_time()
        self.criar_jogador(time=time, nome="Atacante Um", gols=2, numero_camisa=9)
        self.criar_jogador(time=time, nome="Meia Um", gols=3, numero_camisa=8)
        r = self.client.get(f"{self.URL}resumo/")
        self.assertEqual(r.data["total_gols"], 5)

    def test_ct_072_resumo_com_base_vazia(self):
        r = self.client.get(f"{self.URL}resumo/")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.data["total"], 0)
        self.assertIsNone(r.data["media_gols"])

    def test_ct_073_resumo_com_metodo_nao_permitido(self):
        self.assertEqual(self.client.post(f"{self.URL}resumo/", {}, format="json").status_code, 405)


# ---------------------------------------------------------------------------
# PARTIDA
# ---------------------------------------------------------------------------
class PartidaAPITests(BaseAPITestCase):
    URL = "/api/partidas/"

    def corpo(self, mandante, visitante, **extra):
        dados = {
            "data_hora": "2026-12-20T16:00:00-03:00",
            "local": "Vila Belmiro",
            "rodada": 1,
            "status": "agendada",
            "mandante": mandante.id,
            "visitante": visitante.id,
        }
        dados.update(extra)
        return dados

    def dois_times(self):
        return self.criar_time(nome="Santos"), self.criar_time(nome="Palmeiras")

    def test_ct_080_cadastro_valido(self):
        a, b = self.dois_times()
        r = self.client.post(self.URL, self.corpo(a, b), format="json")
        self.assertEqual(r.status_code, 201)
        self.assertEqual(r.data["mandante"], a.id)
        self.assertEqual(r.data["visitante"], b.id)

    def test_ct_081_status_padrao_e_agendada(self):
        a, b = self.dois_times()
        dados = self.corpo(a, b)
        del dados["status"]
        r = self.client.post(self.URL, dados, format="json")
        self.assertEqual(r.status_code, 201)
        self.assertEqual(r.data["status"], "agendada")

    def test_ct_082_mandante_inexistente(self):
        a, b = self.dois_times()
        r = self.client.post(self.URL, self.corpo(Time(id=999999), b), format="json")
        self.assertEqual(r.status_code, 400)
        self.assertIn("mandante", r.data)

    def test_ct_083_visitante_inexistente(self):
        a, b = self.dois_times()
        r = self.client.post(self.URL, self.corpo(a, Time(id=999999)), format="json")
        self.assertEqual(r.status_code, 400)
        self.assertIn("visitante", r.data)

    def test_ct_084_partida_repetida_na_mesma_rodada(self):
        a, b = self.dois_times()
        self.assertEqual(self.client.post(self.URL, self.corpo(a, b), format="json").status_code, 201)
        r = self.client.post(self.URL, self.corpo(a, b), format="json")
        self.assertEqual(r.status_code, 400)

    def test_ct_085_mesmo_confronto_em_outra_rodada_e_permitido(self):
        a, b = self.dois_times()
        self.assertEqual(self.client.post(self.URL, self.corpo(a, b, rodada=1), format="json").status_code, 201)
        self.assertEqual(self.client.post(self.URL, self.corpo(a, b, rodada=2), format="json").status_code, 201)

    @expectedFailure
    def test_ct_086_time_nao_pode_jogar_contra_si_mesmo(self):
        """BUG (regra de negocio): mandante e visitante iguais sao aceitos."""
        a, _ = self.dois_times()
        r = self.client.post(self.URL, self.corpo(a, a), format="json")
        self.assertEqual(r.status_code, 400)

    def test_ct_087_status_invalido(self):
        a, b = self.dois_times()
        r = self.client.post(self.URL, self.corpo(a, b, status="cancelada"), format="json")
        self.assertEqual(r.status_code, 400)

    def test_ct_088_data_invalida_e_campo_ausente(self):
        a, b = self.dois_times()
        r = self.client.post(self.URL, self.corpo(a, b, data_hora="amanha"), format="json")
        self.assertEqual(r.status_code, 400)
        dados = self.corpo(a, b)
        del dados["local"]
        self.assertEqual(self.client.post(self.URL, dados, format="json").status_code, 400)

    def test_ct_089_rodada_negativa(self):
        a, b = self.dois_times()
        r = self.client.post(self.URL, self.corpo(a, b, rodada=-1), format="json")
        self.assertEqual(r.status_code, 400)

    def test_ct_090_listagem_e_detalhe(self):
        partida = self.criar_partida()
        self.assertEqual(self.client.get(self.URL).status_code, 200)
        self.assertEqual(self.client.get(f"{self.URL}{partida.id}/").status_code, 200)
        self.assertEqual(self.client.get(f"{self.URL}999999/").status_code, 404)

    def test_ct_091_put_e_patch(self):
        partida = self.criar_partida()
        r = self.client.patch(f"{self.URL}{partida.id}/", {"status": "finalizada"}, format="json")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.data["status"], "finalizada")
        r = self.client.put(f"{self.URL}{partida.id}/", {"status": "finalizada"}, format="json")
        self.assertEqual(r.status_code, 400)

    def test_ct_092_put_patch_em_id_inexistente(self):
        a, b = self.dois_times()
        self.assertEqual(self.client.put(f"{self.URL}999999/", self.corpo(a, b), format="json").status_code, 404)
        self.assertEqual(self.client.patch(f"{self.URL}999999/", {"local": "X"}, format="json").status_code, 404)

    def test_ct_093_delete_partida_sem_gols(self):
        partida = self.criar_partida()
        self.assertEqual(self.client.delete(f"{self.URL}{partida.id}/").status_code, 204)
        self.assertEqual(self.client.delete(f"{self.URL}{partida.id}/").status_code, 404)

    def test_ct_094_delete_partida_apaga_os_gols_em_cascata(self):
        """Gol.partida usa CASCADE: apagar a partida apaga seus gols."""
        gol = self.criar_gol()
        r = self.client.delete(f"{self.URL}{gol.partida_id}/")
        self.assertEqual(r.status_code, 204)
        self.assertFalse(Gol.objects.filter(id=gol.id).exists())
        # o jogador continua existindo
        self.assertTrue(Jogador.objects.filter(id=gol.jogador_id).exists())


# ---------------------------------------------------------------------------
# GOL
# ---------------------------------------------------------------------------
class GolAPITests(BaseAPITestCase):
    URL = "/api/gols/"

    def corpo(self, jogador, partida, **extra):
        dados = {"minuto": 23, "tipo": "normal", "tempo": "primeiro", "jogador": jogador.id, "partida": partida.id}
        dados.update(extra)
        return dados

    def test_ct_100_cadastro_valido(self):
        jogador, partida = self.criar_jogador(), self.criar_partida()
        r = self.client.post(self.URL, self.corpo(jogador, partida), format="json")
        self.assertEqual(r.status_code, 201)
        self.assertEqual(r.data["jogador"], jogador.id)
        self.assertEqual(r.data["partida"], partida.id)

    def test_ct_101_observacao_e_opcional(self):
        jogador, partida = self.criar_jogador(), self.criar_partida()
        r = self.client.post(self.URL, self.corpo(jogador, partida), format="json")
        self.assertEqual(r.status_code, 201)
        r = self.client.post(self.URL, self.corpo(jogador, partida, observacao="Chute de fora da area"), format="json")
        self.assertEqual(r.status_code, 201)

    def test_ct_102_jogador_inexistente(self):
        partida = self.criar_partida()
        r = self.client.post(self.URL, self.corpo(Jogador(id=999999), partida), format="json")
        self.assertEqual(r.status_code, 400)
        self.assertIn("jogador", r.data)

    def test_ct_103_partida_inexistente(self):
        jogador = self.criar_jogador()
        r = self.client.post(self.URL, self.corpo(jogador, Partida(id=999999)), format="json")
        self.assertEqual(r.status_code, 400)
        self.assertIn("partida", r.data)

    def test_ct_104_tipo_e_tempo_invalidos(self):
        jogador, partida = self.criar_jogador(), self.criar_partida()
        self.assertEqual(self.client.post(self.URL, self.corpo(jogador, partida, tipo="bicicleta"), format="json").status_code, 400)
        self.assertEqual(self.client.post(self.URL, self.corpo(jogador, partida, tempo="prorrogacao"), format="json").status_code, 400)

    def test_ct_105_minuto_negativo_ou_texto(self):
        jogador, partida = self.criar_jogador(), self.criar_partida()
        self.assertEqual(self.client.post(self.URL, self.corpo(jogador, partida, minuto=-1), format="json").status_code, 400)
        self.assertEqual(self.client.post(self.URL, self.corpo(jogador, partida, minuto="abc"), format="json").status_code, 400)

    @expectedFailure
    def test_ct_106_minuto_absurdo_deveria_dar_400(self):
        """BUG (regra de negocio): minuto 500 e aceito, nao ha limite maximo."""
        jogador, partida = self.criar_jogador(), self.criar_partida()
        r = self.client.post(self.URL, self.corpo(jogador, partida, minuto=500), format="json")
        self.assertEqual(r.status_code, 400)

    def test_ct_107_campo_obrigatorio_ausente(self):
        jogador, partida = self.criar_jogador(), self.criar_partida()
        dados = self.corpo(jogador, partida)
        del dados["minuto"]
        self.assertEqual(self.client.post(self.URL, dados, format="json").status_code, 400)

    def test_ct_108_listagem_detalhe_e_404(self):
        gol = self.criar_gol()
        self.assertEqual(self.client.get(self.URL).status_code, 200)
        self.assertEqual(self.client.get(f"{self.URL}{gol.id}/").status_code, 200)
        self.assertEqual(self.client.get(f"{self.URL}999999/").status_code, 404)

    def test_ct_109_patch_e_put(self):
        gol = self.criar_gol()
        r = self.client.patch(f"{self.URL}{gol.id}/", {"minuto": 45, "tempo": "segundo"}, format="json")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.data["minuto"], 45)
        r = self.client.put(f"{self.URL}{gol.id}/", {"minuto": 45}, format="json")
        self.assertEqual(r.status_code, 400)

    def test_ct_110_patch_com_jogador_inexistente(self):
        gol = self.criar_gol()
        r = self.client.patch(f"{self.URL}{gol.id}/", {"jogador": 999999}, format="json")
        self.assertEqual(r.status_code, 400)

    def test_ct_111_put_patch_em_id_inexistente(self):
        jogador, partida = self.criar_jogador(), self.criar_partida()
        self.assertEqual(self.client.put(f"{self.URL}999999/", self.corpo(jogador, partida), format="json").status_code, 404)
        self.assertEqual(self.client.patch(f"{self.URL}999999/", {"minuto": 1}, format="json").status_code, 404)

    def test_ct_112_delete(self):
        gol = self.criar_gol()
        self.assertEqual(self.client.delete(f"{self.URL}{gol.id}/").status_code, 204)
        self.assertEqual(self.client.delete(f"{self.URL}{gol.id}/").status_code, 404)

    def test_ct_113_ordenacao_por_partida_e_minuto(self):
        partida = self.criar_partida()
        jogador = self.criar_jogador()
        self.criar_gol(jogador=jogador, partida=partida, minuto=70)
        self.criar_gol(jogador=jogador, partida=partida, minuto=5)
        r = self.client.get(self.URL)
        self.assertEqual([g["minuto"] for g in r.data], [5, 70])
