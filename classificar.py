
import json
import sys
from pathlib import Path


LIMITE_CUSTO = 3000
LIMITE_PRAZO = 5

ROTULOS_CAMPOS = {
  "custo_reais": "custo",
  "prazo_dias_uteis": "prazo de entrega",
  "pessoas": "número de pessoas atendidas"
}


def carregar_propostas():

  caminho = Path(__file__).with_name("propostas.json")

  with caminho.open("r", encoding="utf-8") as arquivo:
    return json.load(arquivo)


def validar_proposta(proposta):

  motivos = []

  for campo, rotulo in ROTULOS_CAMPOS.items():
    if proposta.get(campo) is None:
      motivos.append(f"Informação ausente: {rotulo}")

  if proposta.get("custo_reais") is not None and proposta["custo_reais"] > LIMITE_CUSTO:
    motivos.append("Custo acima de R$ 3.000")

  if proposta.get("prazo_dias_uteis") is not None and proposta["prazo_dias_uteis"] > LIMITE_PRAZO:
    motivos.append("Prazo superior a 5 dias úteis")

  return motivos


def classificar_propostas(propostas):

  aprovadas = []
  reprovadas = []

  for proposta in propostas:
    motivos = validar_proposta(proposta)

    if motivos:
      reprovadas.append({
        "proposta": proposta,
        "motivos": motivos
      })
    else:
      aprovadas.append(proposta)

  aprovadas.sort(
    key=lambda proposta: (
      -proposta["pessoas"],
      proposta["custo_reais"],
      proposta["id"]
    )
  )

  return aprovadas, reprovadas


def exibir_resultado(aprovadas, reprovadas):

  print("\n=== PROPOSTAS APROVADAS ===")

  for posicao, proposta in enumerate(aprovadas, start=1):
    print(
      f"{posicao}º lugar - Proposta {proposta['id']} | "
      f"Custo: R$ {proposta['custo_reais']:.2f} | "
      f"Prazo: {proposta['prazo_dias_uteis']} dias úteis | "
      f"Pessoas atendidas: {proposta['pessoas']}"
    )

  print("\n=== PROPOSTAS FORA DA CLASSIFICAÇÃO ===")

  for item in reprovadas:
    proposta = item["proposta"]

    print(f"\nProposta {proposta['id']}:")

    print("Motivos da reprovação:")

    for motivo in item["motivos"]:
      print(f"- {motivo}")


def main():
  try:
    sys.stdout.reconfigure(encoding="utf-8")
  except (AttributeError, ValueError):
    pass

  propostas = carregar_propostas()

  aprovadas, reprovadas = classificar_propostas(propostas)

  exibir_resultado(aprovadas, reprovadas)


if __name__ == "__main__":
  main()
