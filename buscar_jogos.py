import os
import requests
from dotenv import load_dotenv

load_dotenv()
chave = os.getenv("FOOTBALL_DATA_KEY")

if chave == None:
    print("chave nao encontrada")
else:
    print("chave encontrada")

cabecalho = {"X-Auth-Token": chave}    
url = "https://api.football-data.org/v4/competitions/BSA/matches"
resposta = requests.get(url, headers=cabecalho)
print(resposta.status_code)

dados = resposta.json()
jogos = dados["matches"]
print(len(jogos))

for jogo in jogos[:5]:
    rodada = jogo["matchday"]
    time_casa = jogo["homeTeam"]["shortName"]
    time_fora = jogo["awayTeam"]["shortName"]
    gols_casa = jogo["score"]["fullTime"]["home"]
    gols_fora = jogo["score"]["fullTime"]["away"]
    print(f"Rodada:{rodada}. Placar: {time_casa} {gols_casa} x {gols_fora} {time_fora}")  