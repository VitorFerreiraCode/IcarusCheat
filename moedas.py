import json

from rota import selecionar_perfil

LIMITE_MOEDAS = 9999999
TODAS_MOEDAS = [
    "Exotic_Red",
    "Refund",
    "Exotic1",
    "Credits",
    "Biomass",
    "License",
    "Licence",
    "Exotic_Uranium",
]

DICIONARIO_MOEDAS = {
    "Credits": "Creditos",
    "Refund": "Reembolso",
    "Exotics": "Exoticos",
    "Ren": "Ren",
    "Exotic1": "Exoticos",
    "Exotic_Red": "Exoticos Vermelhos",
    "Biomass": "Biomassa",
    "License": "Licenca",
    "Licence": "Licenca",
    "Exotic_Uranium": "Uranio Exotico",
    "Meta_Currency": "Moeda Meta",
    "Meta_Exotic": "Exoticos",
}


def carregar_dados_perfil(caminho_perfil=None):
    """Le o Profile.json e retorna os dados do jogador."""
    perfil = selecionar_perfil(caminho_perfil)
    if not perfil:
        return None

    caminho_arquivo = perfil / "Profile.json"

    try:
        with open(caminho_arquivo, "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except (FileNotFoundError, json.JSONDecodeError):
        return None


def obter_moedas(dados_do_jogo):
    """Retorna as moedas em formato pronto para exibicao."""
    if not dados_do_jogo:
        return []

    moedas = []
    for recurso in dados_do_jogo.get("MetaResources", []):
        codigo = recurso.get("MetaRow", "Desconhecida")
        moedas.append(
            {
                "codigo": codigo,
                "nome": traduzir_moeda(codigo),
                "quantidade": recurso.get("Count", 0),
            }
        )

    return moedas


def traduzir_moeda(codigo):
    """Traduz nomes tecnicos conhecidos e formata os demais."""
    if codigo in DICIONARIO_MOEDAS:
        return DICIONARIO_MOEDAS[codigo]

    return codigo.replace("_", " ").strip().title() or "Desconhecida"


def limitar_quantidade(valor):
    """Garante o limite aceito pela ferramenta."""
    try:
        numero = int(valor)
    except (TypeError, ValueError):
        numero = 0

    return max(0, min(numero, LIMITE_MOEDAS))


def atualizar_moeda(dados_do_jogo, codigo, quantidade):
    """Atualiza uma moeda no dicionario carregado."""
    if not dados_do_jogo:
        return False

    quantidade = limitar_quantidade(quantidade)
    for recurso in dados_do_jogo.get("MetaResources", []):
        if recurso.get("MetaRow") == codigo:
            recurso["Count"] = quantidade
            return True

    dados_do_jogo.setdefault("MetaResources", []).append({"MetaRow": codigo, "Count": quantidade})
    return True


def resetar_moedas(dados_do_jogo):
    """Zera todas as moedas existentes no perfil."""
    if not dados_do_jogo:
        return False

    for recurso in dados_do_jogo.get("MetaResources", []):
        recurso["Count"] = 0

    return True


def obter_todas_moedas(dados_do_jogo):
    """Adiciona todas as moedas conhecidas que ainda nao existem."""
    if not dados_do_jogo:
        return 0

    recursos = dados_do_jogo.setdefault("MetaResources", [])
    existentes = {recurso.get("MetaRow") for recurso in recursos}
    adicionadas = 0

    for codigo in TODAS_MOEDAS:
        if codigo in existentes:
            continue

        recursos.append({"MetaRow": codigo, "Count": 0})
        adicionadas += 1

    return adicionadas


def salvar_dados_perfil(caminho_perfil, dados_do_jogo):
    """Salva o Profile.json."""
    perfil = selecionar_perfil(caminho_perfil)
    if not perfil or dados_do_jogo is None:
        return False

    caminho_arquivo = perfil / "Profile.json"
    with open(caminho_arquivo, "w", encoding="utf-8") as arquivo:
        json.dump(dados_do_jogo, arquivo, ensure_ascii=False, separators=(",", ":"))

    return True


def listar_moedas(dados_do_jogo):
    """Mantem a saida antiga por terminal."""
    for moeda in obter_moedas(dados_do_jogo):
        print(f"Moeda: {moeda['nome'].ljust(15)} | Saldo: {moeda['quantidade']}")
