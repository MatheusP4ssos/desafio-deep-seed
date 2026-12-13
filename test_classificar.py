import unittest

from classificar import classificar_propostas, validar_proposta


def proposta(codigo, custo, prazo, pessoas):
  return {
    "id": codigo,
    "custo_reais": custo,
    "prazo_dias_uteis": prazo,
    "pessoas": pessoas
  }


class TestesClassificacao(unittest.TestCase):

  def test_aprovada_nos_limites_maximos(self):
    self.assertEqual(validar_proposta(proposta("T", 3000, 5, 10)), [])

  def test_aprovada_com_custo_zero(self):
    self.assertEqual(validar_proposta(proposta("T", 0, 5, 10)), [])

  def test_reprovada_por_prazo_ausente(self):
    self.assertEqual(
      validar_proposta(proposta("T", 1000, None, 10)),
      ["Informação ausente: prazo de entrega"]
    )

  def test_reprovada_por_custo_excedido(self):
    self.assertEqual(
      validar_proposta(proposta("T", 3100, 5, 10)),
      ["Custo acima de R$ 3.000"]
    )

  def test_reprovada_por_prazo_excedido(self):
    self.assertEqual(
      validar_proposta(proposta("T", 1000, 6, 10)),
      ["Prazo superior a 5 dias úteis"]
    )

  def test_ordenacao_e_separacao(self):
    propostas = [
      proposta("B", 2500, 3, 60),
      proposta("A", 2400, 4, 60),
      proposta("G", 0, 5, 20),
      proposta("F", 3000, 5, 50),
      proposta("C", 3100, 2, 90),
      proposta("D", 2200, None, 80),
      proposta("E", 1800, 6, 70)
    ]

    aprovadas, reprovadas = classificar_propostas(propostas)

    self.assertEqual([p["id"] for p in aprovadas], ["A", "B", "F", "G"])
    self.assertEqual([item["proposta"]["id"] for item in reprovadas], ["C", "D", "E"])


if __name__ == "__main__":
  unittest.main()
