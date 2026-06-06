import json

from rota import selecionar_perfil


def gerar_tabela_xp():
    """Gera a tabela completa de XP necessario para cada nivel ate o 100."""
    tabela_xp = [
        0, 2400, 8610, 18730, 32530, 48630, 67830, 89430, 111030, 135030,
        161500, 194400, 227300, 260200, 293100, 326000, 380800, 435600,
        490400, 545200, 600000,
    ]

    for i in range(21, 101):
        ultimo_xp = tabela_xp[-1]
        if 21 <= i <= 25:
            passo = 75000
        elif 26 <= i <= 30:
            passo = 85000
        elif 31 <= i <= 35:
            passo = 108400
        elif 36 <= i <= 40:
            passo = 121600
        elif 41 <= i <= 45:
            passo = 130000
        elif 46 <= i <= 50:
            passo = 138000
        else:
            passo = 144000

        tabela_xp.append(ultimo_xp + passo)

    return tabela_xp


def calcular_status(xp_personagem):
    """Calcula nivel, pontos de talento e pontos de projeto com base no XP."""
    tabela_xp = gerar_tabela_xp()
    nivel = 0

    for i, xp_necessario in enumerate(tabela_xp):
        if xp_personagem >= xp_necessario:
            nivel = i
        else:
            break

    talentos = 0
    projetos = 0

    for i in range(1, nivel + 1):
        if i <= 60:
            talentos += 1 if i % 2 != 0 else 2

        projetos += 4 if i % 2 != 0 else 3

    return nivel, talentos, projetos


def xp_para_nivel(nivel):
    """Retorna o XP minimo para o nivel desejado."""
    try:
        nivel = int(nivel)
    except (TypeError, ValueError):
        nivel = 0

    tabela_xp = gerar_tabela_xp()
    nivel = max(0, min(nivel, len(tabela_xp) - 1))
    return tabela_xp[nivel]


def carregar_dados_perfil(caminho_perfil=None):
    """Le o Characters.json e retorna os dados brutos."""
    perfil = selecionar_perfil(caminho_perfil)
    if not perfil:
        return None

    caminho_arquivo = perfil / "Characters.json"

    try:
        with open(caminho_arquivo, "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except (FileNotFoundError, json.JSONDecodeError):
        return None


def obter_personagens(dados_do_jogo):
    """Processa o JSON e retorna cada prospector com seus dados calculados."""
    if not dados_do_jogo:
        return []

    personagens = []

    for indice, texto_json in enumerate(dados_do_jogo.get("Characters.json", [])):
        try:
            personagem = json.loads(texto_json)
        except json.JSONDecodeError:
            continue

        xp = personagem.get("XP", 0)
        nivel, pontos_talento, pontos_projeto = calcular_status(xp)
        talentos = personagem.get("Talents", [])

        personagens.append(
            {
                "nome": personagem.get("CharacterName", "Desconhecido"),
                "indice": indice,
                "xp": xp,
                "nivel": nivel,
                "pontos_talento": pontos_talento,
                "pontos_projeto": pontos_projeto,
                "vivo": not personagem.get("IsDead", False),
                "abandonado": personagem.get("IsAbandoned", False),
                "mundo_atual": personagem.get("LastProspectId", "Nenhum"),
                "talentos": talentos,
                "dados_brutos": personagem,
            }
        )

    return personagens


def atualizar_personagem(dados_do_jogo, indice, personagem):
    """Atualiza o JSON bruto de um personagem dentro de Characters.json."""
    if not dados_do_jogo:
        return False

    lista = dados_do_jogo.get("Characters.json", [])
    if not 0 <= indice < len(lista):
        return False

    lista[indice] = json.dumps(personagem, ensure_ascii=False, separators=(",", ":"))
    return True


def aplicar_nivel(personagem, nivel):
    """Aplica o XP minimo do nivel escolhido ao personagem bruto."""
    personagem["XP"] = xp_para_nivel(nivel)
    return personagem


def reviver(personagem):
    """Marca o personagem como vivo."""
    personagem["IsDead"] = False
    return personagem


def salvar_dados_perfil(caminho_perfil, dados_do_jogo):
    """Salva o Characters.json."""
    perfil = selecionar_perfil(caminho_perfil)
    if not perfil or dados_do_jogo is None:
        return False

    caminho_arquivo = perfil / "Characters.json"
    with open(caminho_arquivo, "w", encoding="utf-8") as arquivo:
        json.dump(dados_do_jogo, arquivo, ensure_ascii=False, separators=(",", ":"))

    return True


def listar_prospectores(dados_do_jogo):
    """Mantem a saida antiga por terminal."""
    for personagem in obter_personagens(dados_do_jogo):
        print(f"Nome: {personagem['nome']}")
        print(f"Nivel: {personagem['nivel']}")
        print(f"XP Total: {personagem['xp']}")
        print(f"Pontos de Talento Total: {personagem['pontos_talento']}")
        print(f"Pontos de Projeto Total: {personagem['pontos_projeto']}")
        print("-" * 60)


if __name__ == "__main__":
    dados = carregar_dados_perfil()
    listar_prospectores(dados)
