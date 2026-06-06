# Icarus Editor

Feito por VNXXRZ.

Link para Download: https://bit.ly/49MDWCJ

Ferramenta com interface grafica para editar dados locais do jogo Icarus.

## O que ela faz

- Encontra automaticamente o perfil local do Icarus.
- Permite selecionar ou trocar manualmente a pasta do perfil.
- Altera moedas do perfil, com limite maximo de `9999999`.
- Adiciona todas as moedas conhecidas quando elas ainda nao existem no perfil.
- Reseta todas as moedas depois de uma confirmacao.
- Lista prospectores do perfil.
- Permite definir o nivel desejado de um prospector.
- Revive prospectores marcados como mortos.
- Mostra talentos ativos por prospector.
- Mostra talentos desativados conhecidos pela ferramenta.
- Permite alterar o rank de talentos.
- Permite desbloquear todos os talentos conhecidos de uma vez.

## Arquivos editados

A ferramenta altera os arquivos locais do perfil:

- `Profile.json`
- `Characters.json`

O caminho padrao usado pelo jogo fica em:

```text
%LOCALAPPDATA%\Icarus\Saved\PlayerData
```

Tambem e possivel clicar em `Selecionar pasta` e escolher a pasta `PlayerData` ou a propria pasta do perfil.

## Usar o executavel

O `.exe` gerado fica em:

```text
dist\IcarusEditor.exe
```

Basta abrir esse arquivo para usar a ferramenta.

## Rodar pelo Python

Se quiser rodar pelo codigo fonte:

```powershell
python main.py
```

## Gerar o executavel novamente

Com o PyInstaller instalado:

```powershell
python -m PyInstaller --onefile --windowed --name IcarusEditor main.py
```

O executavel novo sera criado em:

```text
dist\IcarusEditor.exe
```

## Observacao

Feche o jogo antes de salvar alteracoes para evitar conflito com os arquivos do perfil.
