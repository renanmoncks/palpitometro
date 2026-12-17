def resultado(gols_casa, gols_fora):
    if gols_casa > gols_fora:
        return "casa"
    elif gols_fora > gols_casa:
        return "fora"
    else:
        return "empate"

jogos = [
    {"casa": "Vasco", "fora": "Flamengo", "gols_casa": 2, "gols_fora": 1},
    {"casa": "Botafogo", "fora": "Vasco", "gols_casa": 0, "gols_fora": 0},
    {"casa": "Flamengo", "fora": "Botafogo", "gols_casa": 3, "gols_fora": 1},
]
pontos = {}
for jogo in jogos:
    time_casa = jogo["casa"]
    time_fora = jogo["fora"]
    gols_casa = jogo["gols_casa"]
    gols_fora = jogo["gols_fora"]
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

print(pontos)
