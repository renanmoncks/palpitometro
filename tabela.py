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

tabela = {}
for jogo in jogos:
    time_casa = jogo["homeTeam"]["shortName"]
    time_fora = jogo["awayTeam"]["shortName"]
    gols_casa = jogo["score"]["fullTime"]["home"]
    gols_fora = jogo["score"]["fullTime"]["away"]
    if time_casa not in tabela:
        tabela[time_casa] = {"pontos": 0, "vitorias": 0, "empates": 0, "derrotas": 0, "jogos": 0, "gols_pro": 0, "gols_contra": 0}
    if time_fora not in tabela:
            tabela[time_fora] = {"pontos": 0, "vitorias": 0, "empates": 0, "derrotas": 0, "jogos": 0, "gols_pro": 0, "gols_contra": 0}
    if resultado(gols_casa, gols_fora) == "casa":
        tabela[time_casa]["pontos"] += 3
        tabela[time_casa]["vitorias"] += 1
        tabela[time_fora]["derrotas"] += 1
    if resultado(gols_casa, gols_fora) == "fora":
         tabela[time_fora]["pontos"] += 3
         tabela[time_fora]["vitorias"] += 1
         tabela[time_casa]["derrotas"] += 1
    if resultado(gols_casa, gols_fora) == "empate":
         tabela[time_casa]["pontos"] += 1
         tabela[time_fora]["pontos"] += 1
         tabela[time_fora]["empates"] += 1
         tabela[time_casa]["empates"] += 1
    tabela[time_casa]["jogos"] += 1
    tabela[time_fora]["jogos"] += 1
    tabela[time_casa]["gols_pro"] += gols_casa
    tabela[time_casa]["gols_contra"] += gols_fora
    tabela[time_fora]["gols_pro"] += gols_fora
    tabela[time_fora]["gols_contra"] += gols_casa

def desempate(time):
     pontos =  tabela[time]["pontos"]
     vitorias = tabela[time]["vitorias"]
     saldo_gols = (tabela[time]["gols_pro"] - tabela[time]["gols_contra"])
     gols_pro = tabela[time]["gols_pro"]
     return (pontos, vitorias, saldo_gols, gols_pro)
classificacao = sorted(tabela, key=desempate, reverse=True)

for i in range(len(classificacao)):
     posicao = i + 1
     time = classificacao[i]
     saldo = (tabela[time]["gols_pro"] - tabela[time]["gols_contra"])
     print(f"{posicao}. {time} - {tabela[time]['pontos']} pts | {tabela[time]['jogos']}J {tabela[time]['vitorias']}V {tabela[time]['empates']}E {tabela[time]['derrotas']}D | {tabela[time]['gols_pro']}:{tabela[time]['gols_contra']} ({saldo})")
     
