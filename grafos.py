import heapq
import math
import time
from typing import Optional

ORIGEM = "Pestano"

    # GRAFOS - BAIRROS PELOTAS
grafo: dict[str, dict[str, dict[str, float]]] = {

    # TRÊS VENDAS 
    "Leopoldo Brod": {
        "Pestano":        {"distancia": 2.0, "tempo": 5},
        "Getúlio Vargas": {"distancia": 1.2, "tempo": 3},
        "Vila Princesa":  {"distancia": 1.0, "tempo": 3},
        "Lindóia":        {"distancia": 2.4, "tempo": 6},
    },
    "Pestano": {
        "Leopoldo Brod":   {"distancia": 2.0, "tempo": 5},
        "Santa Terezinha": {"distancia": 2.1, "tempo": 5},
        "Cohab Pestano":   {"distancia": 1.3, "tempo": 4},
        "Cohab Tablada":   {"distancia": 2.5, "tempo": 6},
    },
    "Santa Terezinha": {
        "Pestano":       {"distancia": 2.1, "tempo": 5},
        "Cohab Tablada": {"distancia": 1.5, "tempo": 4},
        "Centro":        {"distancia": 5.2, "tempo": 12},
    },
    "Cohab Tablada": {
        "Santa Terezinha": {"distancia": 1.5, "tempo": 4},
        "Centro":          {"distancia": 4.8, "tempo": 11},
        "Lindóia":         {"distancia": 2.0, "tempo": 5},
    },
    "Lindóia": {
        "Leopoldo Brod": {"distancia": 2.4, "tempo": 6},
        "Cohab Lindóia": {"distancia": 1.0, "tempo": 2},
        "Cohab Tablada": {"distancia": 2.0, "tempo": 5},
        "Santa Rita":    {"distancia": 1.7, "tempo": 4},
    },
    "Getúlio Vargas": {
        "Leopoldo Brod": {"distancia": 1.2, "tempo": 3},
        "Bairro Jardim": {"distancia": 1.8, "tempo": 4},
        "Santos Dumont": {"distancia": 1.5, "tempo": 4},
    },
    "Santos Dumont": {
        "Getúlio Vargas": {"distancia": 1.5, "tempo": 4},
        "Aeroporto":      {"distancia": 2.2, "tempo": 5},
        "Itamaraty":      {"distancia": 1.9, "tempo": 5},
    },
    "Itamaraty": {
        "Santos Dumont": {"distancia": 1.9, "tempo": 5},
        "Silveira":      {"distancia": 1.4, "tempo": 4},
        "Agrícola":      {"distancia": 2.1, "tempo": 5},
    },

    # CENTRO 
    "Centro": {
        "Santa Terezinha": {"distancia": 5.2, "tempo": 12},
        "Cohab Tablada":   {"distancia": 4.8, "tempo": 11},
        "Areal":           {"distancia": 3.0, "tempo": 8},
        "Fragata":         {"distancia": 3.8, "tempo": 10},
        "Porto":           {"distancia": 2.0, "tempo": 5},
        "Laranjal":        {"distancia": 11.0, "tempo": 22},
        "São Gonçalo":     {"distancia": 4.2, "tempo": 10},
    },
    "Porto": {
        "Centro":    {"distancia": 2.0, "tempo": 5},
        "Doquinhas": {"distancia": 1.3, "tempo": 3},
        "Caieira":   {"distancia": 1.8, "tempo": 4},
        "Balsa":     {"distancia": 3.5, "tempo": 8},
    },
    "Doquinhas": {
        "Porto":   {"distancia": 1.3, "tempo": 3},
        "Caieira": {"distancia": 1.2, "tempo": 3},
    },

    # AREAL 
    "Areal": {
        "Centro":        {"distancia": 3.0, "tempo": 8},
        "Obelisco":      {"distancia": 1.5, "tempo": 4},
        "Baronesa":      {"distancia": 2.2, "tempo": 5},
        "Jardim Europa": {"distancia": 2.5, "tempo": 6},
        "São Gonçalo":   {"distancia": 3.1, "tempo": 7},
    },
    "Obelisco": {
        "Areal":             {"distancia": 1.5, "tempo": 4},
        "Darcy Ribeiro":     {"distancia": 1.4, "tempo": 4},
        "Solar da Figueira": {"distancia": 2.0, "tempo": 5},
    },
    "Baronesa": {
        "Areal":          {"distancia": 2.2, "tempo": 5},
        "Hortêncio Rosa": {"distancia": 1.5, "tempo": 4},
        "Carpena":        {"distancia": 1.1, "tempo": 3},
    },

    # SÃO GONÇALO 
    "São Gonçalo": {
        "Centro":   {"distancia": 4.2, "tempo": 10},
        "Areal":    {"distancia": 3.1, "tempo": 7},
        "Marina":   {"distancia": 1.8, "tempo": 4},
        "Cruzeiro": {"distancia": 2.0, "tempo": 5},
        "Balsa":    {"distancia": 2.7, "tempo": 6},
    },
    "Marina": {
        "São Gonçalo": {"distancia": 1.8, "tempo": 4},
        "Village":     {"distancia": 1.6, "tempo": 4},
        "Umuharama":   {"distancia": 2.0, "tempo": 5},
    },
    "Cruzeiro": {
        "São Gonçalo":      {"distancia": 2.0, "tempo": 5},
        "Fátima":           {"distancia": 1.7, "tempo": 4},
        "Parque Urbano III":{"distancia": 2.3, "tempo": 5},
    },

    "Laranjal": {
        "Centro":                 {"distancia": 11.0, "tempo": 22},
        "Balneário dos Prazeres": {"distancia": 2.1,  "tempo": 5},
        "Valverde":               {"distancia": 3.5,  "tempo": 7},
        "Pontal":                 {"distancia": 4.2,  "tempo": 8},
        "Santo Antônio":          {"distancia": 2.8,  "tempo": 6},
    },
    "Valverde": {
        "Laranjal":    {"distancia": 3.5, "tempo": 7},
        "Costa Verde": {"distancia": 1.5, "tempo": 4},
        "Colina Verde":{"distancia": 1.7, "tempo": 4},
    },
    "Pontal": {
        "Laranjal":            {"distancia": 4.2, "tempo": 8},
        "Recanto de Portugal": {"distancia": 2.0, "tempo": 5},
        "Las Acácias":         {"distancia": 1.8, "tempo": 4},
    },

    # FRAGATA 
    "Fragata": {
        "Centro":                {"distancia": 3.8, "tempo": 10},
        "Cohab Fragata":         {"distancia": 2.1, "tempo": 5},
        "Rodoviária":            {"distancia": 1.5, "tempo": 4},
        "Padre Reus":            {"distancia": 1.9, "tempo": 5},
        "Distrito Industrial II":{"distancia": 4.0, "tempo": 9},
    },
    "Cohab Fragata": {
        "Fragata":             {"distancia": 2.1, "tempo": 5},
        "Virgílio Costa":      {"distancia": 1.6, "tempo": 4},
        "Parque Souza Soares": {"distancia": 1.8, "tempo": 4},
    },
    "Rodoviária": {
        "Fragata":    {"distancia": 1.5, "tempo": 4},
        "Vila Hilda": {"distancia": 1.2, "tempo": 3},
        "Verona":     {"distancia": 1.8, "tempo": 4},
    },

    # BARRAGEM 
    "Barragem": {
        "Parque Urbano I":        {"distancia": 1.7, "tempo": 4},
        "Parque Urbano II":       {"distancia": 2.0, "tempo": 5},
        "Distrito Industrial I":  {"distancia": 2.5, "tempo": 6},
        "Distrito Industrial III":{"distancia": 3.0, "tempo": 7},
    },
    "Parque Urbano I": {
        "Barragem":      {"distancia": 1.7, "tempo": 4},
        "Vila Governaço":{"distancia": 1.5, "tempo": 4},
    },
    "Distrito Industrial I": {
        "Barragem":              {"distancia": 2.5, "tempo": 6},
        "Distrito Industrial II":{"distancia": 3.0, "tempo": 7},
    },
    "Distrito Industrial II": {
        "Fragata":                {"distancia": 4.0, "tempo": 9},
        "Distrito Industrial I":  {"distancia": 3.0, "tempo": 7},
        "Distrito Industrial III":{"distancia": 2.4, "tempo": 6},
    },

    # NÓS
    "Vila Princesa": {}, "Cohab Pestano": {}, "Santa Rita": {}, "Cohab Lindóia": {},
    "Bairro Jardim": {}, "Aeroporto": {}, "Silveira": {}, "Agrícola": {},
    "Caieira": {}, "Balsa": {}, "Jardim Europa": {}, "Darcy Ribeiro": {},
    "Solar da Figueira": {}, "Hortêncio Rosa": {}, "Carpena": {},
    "Village": {}, "Umuharama": {}, "Fátima": {}, "Parque Urbano III": {},
    "Balneário dos Prazeres": {}, "Santo Antônio": {}, "Costa Verde": {},
    "Colina Verde": {}, "Recanto de Portugal": {}, "Las Acácias": {},
    "Padre Reus": {}, "Virgílio Costa": {}, "Parque Souza Soares": {},
    "Vila Hilda": {}, "Verona": {}, "Parque Urbano II": {},
    "Distrito Industrial III": {}, "Vila Governaço": {},
}

#  POSIÇÕES APROXIMADAS

posicoes: dict[str, tuple[float, float]] = {
    "Leopoldo Brod": (95, 80),    "Pestano": (60, 130),
    "Santa Terezinha": (60, 185), "Cohab Tablada": (110, 240),
    "Lindóia": (145, 130),        "Getúlio Vargas": (165, 68),
    "Santos Dumont": (230, 60),   "Itamaraty": (300, 50),
    "Cohab Pestano": (30, 100),   "Vila Princesa": (95, 38),
    "Cohab Lindóia": (155, 175),  "Santa Rita": (195, 160),
    "Bairro Jardim": (195, 30),   "Aeroporto": (275, 28),
    "Silveira": (360, 38),        "Agrícola": (340, 72),
    "Centro": (310, 195),         "Porto": (235, 235),
    "Doquinhas": (175, 270),      "Caieira": (165, 310),
    "Balsa": (200, 350),          "Areal": (390, 240),
    "Obelisco": (445, 195),       "Baronesa": (460, 260),
    "Jardim Europa": (435, 310),  "Darcy Ribeiro": (505, 175),
    "Solar da Figueira": (530, 215), "Hortêncio Rosa": (510, 285),
    "Carpena": (530, 325),        "São Gonçalo": (380, 320),
    "Marina": (445, 370),         "Cruzeiro": (380, 385),
    "Village": (500, 390),        "Umuharama": (530, 355),
    "Fátima": (345, 400),         "Parque Urbano III": (400, 415),
    "Laranjal": (155, 390),       "Balneário dos Prazeres": (90, 370),
    "Valverde": (110, 410),       "Pontal": (85, 390),
    "Santo Antônio": (125, 355),  "Costa Verde": (75, 415),
    "Colina Verde": (80, 345),    "Recanto de Portugal": (60, 405),
    "Las Acácias": (55, 375),     "Fragata": (550, 190),
    "Cohab Fragata": (600, 235),  "Rodoviária": (590, 160),
    "Padre Reus": (620, 195),     "Virgílio Costa": (640, 270),
    "Parque Souza Soares": (640, 230), "Vila Hilda": (635, 140),
    "Verona": (630, 175),         "Barragem": (640, 110),
    "Parque Urbano I": (660, 75), "Parque Urbano II": (660, 50),
    "Distrito Industrial I": (660, 140), "Distrito Industrial II": (610, 115),
    "Distrito Industrial III": (650, 175), "Vila Governaço": (665, 38),
}

def heuristica(a: str, b: str, criterio: str = "distancia") -> float:
    ax, ay = posicoes.get(a, (0, 0))
    bx, by = posicoes.get(b, (0, 0))
    dist_grid = math.hypot(ax - bx, ay - by)
    fator = 0.025 if criterio == "distancia" else 0.06
    return dist_grid * fator

def astar(
    origem: str,
    destino: str,
    criterio: str = "distancia",
) -> tuple[Optional[list[str]], float, float, int]:
    
    fila: list[tuple[float, float, str, list[str]]] = []
    g0 = 0.0
    h0 = heuristica(origem, destino, criterio)
    heapq.heappush(fila, (g0 + h0, g0, origem, [origem]))

    melhor_g: dict[str, float] = {origem: 0.0}
    nos_visitados = 0

    while fila:
        f, g, atual, caminho = heapq.heappop(fila)

        if g > melhor_g.get(atual, float("inf")):
            continue

        nos_visitados += 1

        if atual == destino:
            dist, tempo = _calcular_custo(caminho)
            return caminho, dist, tempo, nos_visitados

        for vizinho, dados in grafo.get(atual, {}).items():
            custo_aresta = dados[criterio]
            g_novo = g + custo_aresta
            if g_novo < melhor_g.get(vizinho, float("inf")):
                melhor_g[vizinho] = g_novo
                h = heuristica(vizinho, destino, criterio)
                heapq.heappush(
                    fila,
                    (g_novo + h, g_novo, vizinho, caminho + [vizinho]),
                )

    return None, 0.0, 0.0, nos_visitados

def _calcular_custo(caminho: list[str]) -> tuple[float, float]:

    dist = tempo = 0.0
    for i in range(len(caminho) - 1):
        dados = grafo.get(caminho[i], {}).get(caminho[i + 1])
        if dados:
            dist  += dados["distancia"]
            tempo += dados["tempo"]
    return round(dist, 2), round(tempo, 1)


def _linha(char: str = "─", n: int = 62) -> str:
    return char * n


def _quebrar_rota(caminho: list[str], largura: int = 55) -> list[str]:

    texto = " → ".join(caminho)
    partes = texto.split(" → ")
    linhas, atual = [], ""
    for i, p in enumerate(partes):
        trecho = p if i == 0 else f" → {p}"
        if len(atual) + len(trecho) > largura and atual:
            linhas.append(atual)
            atual = p
        else:
            atual += trecho
    if atual:
        linhas.append(atual)
    return linhas


def _menu_bairros() -> str:

    bairros = sorted(grafo.keys())
    print()
    for i, b in enumerate(bairros, 1):
        print(f"  {i:>3}. {b}")
    while True:
        try:
            esc = int(input("\n  Número do bairro: "))
            if 1 <= esc <= len(bairros):
                return bairros[esc - 1]
            print("  Número inválido, tente novamente.")
        except ValueError:
            print("  Digite apenas o número.")

def main() -> None:
    print("\n" + _linha("═"))
    print("REVENDA DE GÁS PESTANO — ROTEADOR DE ENTREGAS")
    print(_linha("═"))
    print(f"  Algoritmo  : A* (A Estrela)")
    print(f"  Revenda    : {ORIGEM} ")
    print(_linha("─"))

    print("\n  BAIRRO DO CLIENTE:")
    destino = _menu_bairros()

    if destino == ORIGEM:
        print("\n  O cliente está na própria revenda!")
        return

    print(f"\n  Destino: {destino}")

    print("\n  CRITÉRIO DE OTIMIZAÇÃO:")
    print("    1. Menor distância (km)")
    print("    2. Menor tempo     (min)")
    while True:
        try:
            c = int(input("\n  Escolha [1-2]: "))
            if c in (1, 2):
                criterio = "distancia" if c == 1 else "tempo"
                break
            print("  Opção inválida.")
        except ValueError:
            print("  Digite apenas o número.")

    unidade = "km" if criterio == "distancia" else "min"

    print("\n" + _linha("═"))
    print(f"  CALCULANDO ROTA  ▸  {ORIGEM}  →  {destino}")
    print(_linha("═"))

    t0 = time.perf_counter()
    caminho, dist, tempo, visitados = astar(ORIGEM, destino, criterio)
    ms = (time.perf_counter() - t0) * 1000

    if caminho:
        print(f"\n  Nós avaliados  : {visitados}")
        print(f"  Tempo de busca : {ms:.3f} ms")
        print(_linha("·", 62))
        print(f"  Distância      : {dist:.2f} km")
        print(f"  Tempo de rota  : {tempo:.0f} min")
        print(f"  Paradas        : {len(caminho) - 1}")
        print(f"\n  Rota da entrega:")
        for trecho in _quebrar_rota(caminho):
            print(f"      {trecho}")
    else:
        print(f"\n  Não foi possível encontrar rota até {destino}.")
        print(     "     Verifique se o bairro está conectado ao grafo.")

    print("\n" + _linha("═"))


if __name__ == "__main__":
    main()
