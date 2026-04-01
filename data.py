class Move:
    def __init__(self, nome, tipo, poder, pp, categoria="Fisico"):
        self.nome = nome
        self.tipo = tipo
        self.poder = poder
        self.pp = pp
        self.pp_max = pp
        self.categoria = categoria

class Pokemon:
    def __init__(self, nome, tipo, hp, atk, deff, sp_atk, sp_def, speed, level=5):
        self.nome = nome
        self.tipo = tipo
        self.max_hp = hp
        self.hp = hp
        self.atk = atk
        self.deff = deff
        self.sp_atk = sp_atk
        self.sp_def = sp_def
        self.speed = speed
        self.level = level
        self.moves = []

    def aprender_move(self, move):
        if len(self.moves) < 4:
            self.moves.append(move)

    def restaurar(self):
        self.hp = self.max_hp

# Dados Oficiais GBA
MOVES = {
    "Tackle": Move("Tackle", "Normal", 35, 35),
    "Ember": Move("Ember", "Fogo", 40, 25, "Especial"),
    "Bubble": Move("Bubble", "Agua", 20, 30, "Especial"),
    "Vine Whip": Move("Vine Whip", "Grama", 35, 15),
    "Scratch": Move("Scratch", "Normal", 40, 35)
}

POKEDEX_STATS = {
    "Bulbasaur":  {"stats": (45, 49, 49, 65, 65, 45), "tipo": "Grama", "moves": ["Tackle", "Vine Whip"]},
    "Ivysaur":    {"stats": (60, 62, 63, 80, 80, 60), "tipo": "Grama", "moves": ["Tackle", "Vine Whip"]},
    "Venusaur":   {"stats": (80, 82, 83, 100, 100, 80), "tipo": "Grama", "moves": ["Tackle", "Vine Whip"]},
    "Charmander": {"stats": (39, 52, 43, 60, 50, 65), "tipo": "Fogo", "moves": ["Scratch", "Ember"]},
    "Charmeleon": {"stats": (58, 64, 58, 80, 65, 80), "tipo": "Fogo", "moves": ["Scratch", "Ember"]},
    "Charizard":  {"stats": (78, 84, 78, 109, 85, 100), "tipo": "Fogo", "moves": ["Scratch", "Ember"]},
    "Squirtle":   {"stats": (44, 48, 65, 50, 64, 43), "tipo": "Agua", "moves": ["Tackle", "Bubble"]},
    "Wartortle":  {"stats": (59, 63, 80, 65, 80, 58), "tipo": "Agua", "moves": ["Tackle", "Bubble"]},
    "Blastoise":  {"stats": (79, 83, 100, 85, 105, 78), "tipo": "Agua", "moves": ["Tackle", "Bubble"]}
}

def gerar_pokemon(nome, level=5):
    d = POKEDEX_STATS[nome]
    s = d["stats"]
    p = Pokemon(nome, d["tipo"], s[0], s[1], s[2], s[3], s[4], s[5], level)
    for m in d["moves"]:
        p.aprender_move(MOVES[m])
    return p