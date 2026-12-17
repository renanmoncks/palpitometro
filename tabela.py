import os
import requests
from dotenv import load_dotenv

def resultado(gols_casa, gols_fora):
    if gols_casa > gols_fora:
        return "casa"
    elif gols_fora > gols_casa:
        return "fora"
    else:
        return "empate"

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

pontos = {}
for jogo in jogos:
    time_casa = jogo["homeTeam"]["shortName"]
    time_fora = jogo["awayTeam"]["shortName"]
    gols_casa = jogo["score"]["fullTime"]["home"]
    gols_fora = jogo["score"]["fullTime"]["away"]
    if time_casa not in pontos:
        pontos[time_casa] = 0
    if time_fora not in pontos:
            pontos[time_fora] = 0
    if resultado(gols_casa, gols_fora) == "casa":
        pontos[time_casa] += 3
    if resultado(gols_casa, gols_fora) == "fora":
         pontos[time_fora] += 3
    if resultado(gols_casa, gols_fora) == "empate":
         pontos[time_casa] += 1
         pontos[time_fora] += 1

classificacao = sorted(pontos, key=pontos.get, reverse=True)

for i in range(len(classificacao)):
     posicao = i + 1
     time = classificacao[i]
     print(f"{posicao}. {time} - {pontos[time]} pts")
     
