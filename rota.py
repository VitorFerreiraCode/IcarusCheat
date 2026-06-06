from pathlib import Path


BASE_ICARUS = Path.home() / "AppData" / "Local" / "Icarus" / "Saved" / "PlayerData"
perfil = None


def normalizar_caminho(caminho):
    """Remove PlayerData duplicado quando o caminho corrigido existir."""
    caminho = Path(caminho)
    partes = list(caminho.parts)
    normalizadas = []

    for parte in partes:
        duplicado = (
            normalizadas
            and parte.lower() == "playerdata"
            and normalizadas[-1].lower() == "playerdata"
        )
        if not duplicado:
            normalizadas.append(parte)

    if len(normalizadas) == len(partes):
        return caminho

    corrigido = Path(*normalizadas)
    return corrigido if corrigido.exists() else caminho


def parece_perfil(caminho):
    """Confere se a pasta parece um perfil do Icarus."""
    caminho = Path(caminho)
    return (caminho / "Profile.json").exists() or (caminho / "Characters.json").exists()


def encontrar_base(caminho_base=None):
    """Retorna a pasta base dos perfis do Icarus, quando existir."""
    base = normalizar_caminho(caminho_base) if caminho_base else BASE_ICARUS
    return base if base.exists() else None


def listar_perfis(caminho_base=None):
    """Lista pastas de perfis disponiveis."""
    base = encontrar_base(caminho_base)
    if not base:
        return []

    if parece_perfil(base):
        return [base]

    perfis = [p for p in base.iterdir() if p.is_dir() and parece_perfil(p)]
    return sorted(perfis, key=lambda p: p.name.lower())


def selecionar_perfil(caminho_perfil=None):
    """Seleciona um perfil para compatibilidade com os scripts antigos."""
    global perfil

    if caminho_perfil:
        perfil = normalizar_caminho(caminho_perfil)
        return perfil

    perfis = listar_perfis()
    perfil = perfis[0] if perfis else None
    return perfil
