# -*- coding: utf-8 -*-
"""
Universe for Sale — Tradução PT-BR | Launcher

Launcher gráfico (Windows e Linux) que aplica a tradução PT-BR no jogo.
O jogador só precisa escolher a pasta do jogo instalado. O resto é automático:
  1. encontra os arquivos originais do jogo
  2. faz backup dos originais
  3. gera os arquivos traduzidos (roda os scripts de exportação)
  4. copia os arquivos traduzidos para a pasta do jogo
  5. mostra os créditos e agradece

Como usar (para o jogador):
  - abra o programa (UniverseForSale-PTBR.exe no Windows,
    UniverseForSale-PTBR-linux no Linux), escolha a pasta do jogo
    e clique em APLICAR TRADUÇÃO. Não precisa instalar nada.
  - o jogo instalado (a tradução não verifica como você conseguiu o jogo;
    se puder, compre para apoiar os desenvolvedores)

Como empacotar (para o mantenedor):
  - executável: PyInstaller --onefile --windowed, com os dados
    (Translation/, menu-ptbr/, planilhas) embutidos via --add-data
  - a lógica de exportação é embutida neste arquivo; os scripts
    exportar_*.py ficam no pacote só para transparência
"""

import base64
import csv
import json
import queue
import string
import threading
import os
import re
import shutil
import sys
import tempfile
import unicodedata
from collections import deque
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext, ttk
from datetime import datetime

# ---------------------------------------------------------------------------
# Configuração — o mantenedor edita aqui
# ---------------------------------------------------------------------------
PIX_KEY = "3dcc0edc-872a-4435-b6c1-6ce62b93a08c"  # chave aleatoria do mantenedor (doacao opcional)

# Código Pix "copia e cola" (BR Code/EMV, sem valor fixo: quem doa
# escolhe quanto) e o QR Code dele, embutido em base64 para o
# executável continuar autossuficiente. Ninguém precisa digitar a chave.
PIX_COPIA_E_COLA = "00020126580014br.gov.bcb.pix01363dcc0edc-872a-4435-b6c1-6ce62b93a08c5204000053039865802BR5916DOUGLAS S VIEIRA6011SANTA MARIA62070503***6304B98F"
PIX_QR_PNG_B64 = (
    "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"
)
PROJECT_NAME = "Universe for Sale — Tradução PT-BR"
PROJECT_VERSION = "1.0.2"

# Arquivos do jogo que o patch precisa encontrar (nomes exatos).
# data_fix.json é OPCIONAL: a versão da Epic/Heroic não tem esse arquivo
# (confirmado em teste real, 11/12/2026) — se existir, é traduzido junto;
# se não existir, o launcher segue sem ele.
REQUIRED_FILES = ["dlg_choose_es.json", "dlg_dialoghi_es.json", "data.json"]
OPTIONAL_FILES = ["data_fix.json"]
NEEDED_FILES = REQUIRED_FILES + OPTIONAL_FILES
# Os diálogos já vêm traduzidos no projeto; data.json/data_fix.json são gerados
PRETRANSLATED = ["dlg_choose_es.json", "dlg_dialoghi_es.json"]
GENERATED = ["data.json", "data_fix.json"]

def _resource_dir():
    """Pasta dos dados do projeto.

    No executável (PyInstaller), os dados vão embutidos e são
    extraídos para sys._MEIPASS. Rodando como script, é a pasta
    deste arquivo.
    """
    if getattr(sys, "frozen", False):
        return sys._MEIPASS
    return os.path.dirname(os.path.abspath(__file__))


BASE_DIR = _resource_dir()
TRANSLATION_DIR = os.path.join(BASE_DIR, "Translation")

# Menu e opções são IMAGENS no jogo (sprites por idioma), não texto.
# As versões em PT-BR (editadas sobre a faixa do espanhol, com a fonte do
# próprio jogo) ficam em menu-ptbr/images/ no projeto e o launcher copia
# por cima das originais na pasta images/ do jogo, com backup antes.
# Confirmado em jogo em 11/12/2026: menu principal, cardápio de chás e
# tela de opções em português.
MENU_DIR = os.path.join(BASE_DIR, "menu-ptbr", "images")
MENU_IMAGES = [
    "scelte_menu-sheet0.webp",   # menu principal
    "scelte_menu-sheet2.webp",   # menu principal
    "scelte_menu-sheet4.webp",   # menu principal
    "menu_testi-sheet4.webp",    # cardápio de chás
    "bkg_pausa-sheet4.webp",     # tela de opções
]


# ---------------------------------------------------------------------------
# Lógica (sem interface) — pode ser testada sem abrir a janela
# ---------------------------------------------------------------------------
def find_game_files(game_root):
    """Procura os arquivos do jogo dentro da pasta indicada.

    Retorna dict {nome: caminho} com o primeiro caminho encontrado
    para cada arquivo, ou {} se a pasta não existir.
    """
    found = {}
    if not game_root or not os.path.isdir(game_root):
        return found
    for dirpath, dirnames, filenames in os.walk(game_root):
        # Nunca confundir os arquivos do backup com os arquivos do jogo
        dirnames[:] = [d for d in dirnames if not d.startswith("backup-traducao-ptbr-")]
        for name in filenames:
            if name in NEEDED_FILES and name not in found:
                found[name] = os.path.join(dirpath, name)
        if len(found) == len(NEEDED_FILES):
            break
    return found



# ---------------------------------------------------------------------------
# Detecção automática do jogo
# ---------------------------------------------------------------------------
# Pastas que a varredura completa pula: sistema, caches e lixo que só
# atrasaria a busca (o jogo nunca mora nelas).
_SKIP_DIRS = {
    "windows", "$recycle.bin", "system volume information", "recovery",
    "appdata", "node_modules", ".git", ".cache", "cache", "temp", "tmp",
    "__pycache__", ".venv", "venv", ".tox", "site-packages",
    "programdata", "perflogs", ".steam_linux", "snap", "proc", "sys",
    "dev", "run", "var", "usr", "etc", "boot", "lib", "lib64",
    "microsoft", "google", "mozilla", "adobe", "windowsapps",
    "nvidia corporation", "intel", "amd", "packages", "$winreagent",
}
# Subpastas genéricas onde os arquivos do jogo podem morar; a raiz do
# jogo é a pasta acima delas.
_GENERIC_SUBDIRS = {"data", "www", "game", "files", "assets"}


def _norm_name(name):
    """Nome da pasta sem espaços/pontuação, minúsculo (p/ comparar)."""
    return re.sub(r"[^a-z0-9]", "", name.lower())


def _is_game_folder_name(name):
    return _norm_name(name).startswith("universeforsale")


def _has_game_markers(filenames):
    """Arquivos que só este jogo tem juntos na mesma pasta."""
    names = set(filenames)
    return "dlg_dialoghi_es.json" in names and (
        "data.json" in names or "dlg_choose_es.json" in names
    )


def _game_root_from(path):
    """Sobe pastas genéricas (data/, www/...) até a raiz do jogo."""
    root = path
    for _ in range(3):
        if os.path.basename(root).lower() in _GENERIC_SUBDIRS:
            parent = os.path.dirname(root)
            if parent and parent != root:
                root = parent
                continue
        break
    return root


def _valid_game_dir(path):
    """Pasta existe e contém os arquivos obrigatórios do jogo."""
    if not path or not os.path.isdir(path):
        return False
    found = find_game_files(path)
    return all(name in found for name in REQUIRED_FILES)


def _steam_library_paths():
    """Bibliotecas Steam (registro no Windows + libraryfolders.vdf)."""
    steam_roots = []
    home = os.path.expanduser("~")
    if sys.platform.startswith("win"):
        try:
            import winreg
            for hive, subkey in (
                (winreg.HKEY_CURRENT_USER, r"Software\Valve\Steam"),
                (winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\WOW6432Node\Valve\Steam"),
            ):
                try:
                    with winreg.OpenKey(hive, subkey) as key:
                        for value_name in ("SteamPath", "InstallPath"):
                            try:
                                value, _ = winreg.QueryValueEx(key, value_name)
                                if value:
                                    steam_roots.append(value.replace("/", os.sep))
                            except OSError:
                                pass
                except OSError:
                    pass
        except ImportError:
            pass
        for drive in string.ascii_uppercase[2:]:
            steam_roots += [
                drive + r":\Program Files (x86)\Steam",
                drive + r":\Program Files\Steam",
                drive + r":\Steam",
                drive + r":\SteamLibrary",
            ]
    else:
        steam_roots += [
            os.path.join(home, ".local", "share", "Steam"),
            os.path.join(home, ".steam", "steam"),
            os.path.join(home, ".var", "app", "com.valvesoftware.Steam",
                         ".local", "share", "Steam"),
        ]
    libraries = []
    for root in steam_roots:
        if root and root not in libraries:
            libraries.append(root)
        vdf = os.path.join(root, "steamapps", "libraryfolders.vdf")
        try:
            with open(vdf, encoding="utf-8", errors="ignore") as fh:
                for match in re.findall(r'"path"\s+"([^"]+)"', fh.read()):
                    lib = match.replace("\\\\", "\\")
                    if lib not in libraries:
                        libraries.append(lib)
        except OSError:
            pass
    return libraries


def _known_candidates():
    """Lugares conhecidos: Steam, Epic, Heroic, GOG e pastas comuns."""
    home = os.path.expanduser("~")
    candidates = []

    def add(path):
        if path and path not in candidates:
            candidates.append(path)

    for lib in _steam_library_paths():
        common = os.path.join(lib, "steamapps", "common")
        add(os.path.join(common, "Universe for Sale"))
        try:
            for entry in os.scandir(common):
                if entry.is_dir() and _is_game_folder_name(entry.name):
                    add(entry.path)
        except OSError:
            pass

    if sys.platform.startswith("win"):
        # Epic: manifestos JSON dizem onde cada jogo foi instalado.
        manifests = r"C:\ProgramData\Epic\EpicGamesLauncher\Data\Manifests"
        try:
            for entry in os.scandir(manifests):
                if entry.name.lower().endswith(".item"):
                    try:
                        with open(entry.path, encoding="utf-8",
                                  errors="ignore") as fh:
                            data = json.load(fh)
                        if "universe" in str(data.get("DisplayName", "")).lower():
                            add(data.get("InstallLocation"))
                    except (OSError, ValueError):
                        pass
        except OSError:
            pass
        # Registro de desinstalação + GOG: onde o Windows diz que o
        # jogo foi instalado (rápido, sem varrer disco).
        try:
            import winreg
            uninstall_roots = (
                (winreg.HKEY_LOCAL_MACHINE,
                 r"SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall"),
                (winreg.HKEY_LOCAL_MACHINE,
                 r"SOFTWARE\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall"),
                (winreg.HKEY_CURRENT_USER,
                 r"Software\Microsoft\Windows\CurrentVersion\Uninstall"),
            )
            for hive, subkey in uninstall_roots:
                try:
                    with winreg.OpenKey(hive, subkey) as root_key:
                        index = 0
                        while True:
                            try:
                                name = winreg.EnumKey(root_key, index)
                            except OSError:
                                break
                            index += 1
                            try:
                                with winreg.OpenKey(root_key, name) as key:
                                    display, _ = winreg.QueryValueEx(
                                        key, "DisplayName")
                                    if "universe for sale" not in str(display).lower():
                                        continue
                                    for value_name in ("InstallLocation",
                                                       "DisplayIcon"):
                                        try:
                                            value, _ = winreg.QueryValueEx(
                                                key, value_name)
                                        except OSError:
                                            continue
                                        if value:
                                            value = str(value).strip('"').split(",")[0]
                                            add(value if os.path.isdir(value)
                                                else os.path.dirname(value))
                            except OSError:
                                continue
                except OSError:
                    pass
        except ImportError:
            pass
        # Pastas comuns do usuário e Program Files (só o 1º nível).
        for base in (os.path.join(home, "Desktop"),
                     os.path.join(home, "Downloads"),
                     os.path.join(home, "Documents"),
                     os.path.join(home, "Games"),
                     r"C:\Program Files (x86)", r"C:\Program Files"):
            add(os.path.join(base, "Universe for Sale"))
            try:
                for entry in os.scandir(base):
                    if entry.is_dir() and _is_game_folder_name(entry.name):
                        add(entry.path)
            except OSError:
                pass
        for drive in string.ascii_uppercase[2:]:
            for base in ("Epic Games", "GOG Games", "Games", "Heroic",
                         "SteamLibrary", "Steam"):
                add(os.path.join(drive + ":\\", base, "Universe for Sale"))
                add(os.path.join(drive + ":\\", base, "steamapps",
                                 "common", "Universe for Sale"))
    else:
        for base in (
            os.path.join(home, "Games", "Heroic"),
            os.path.join(home, "Games"),
            os.path.join(home, "GOG Games"),
            os.path.join(home, ".local", "share", "lutris", "runners"),
        ):
            add(os.path.join(base, "Universe for Sale"))
            try:
                for entry in os.scandir(base):
                    if entry.is_dir() and _is_game_folder_name(entry.name):
                        add(entry.path)
            except OSError:
                pass
    return candidates


def detect_known_game_dirs():
    """Só os lugares conhecidos (rápido). Lista de pastas válidas."""
    return [p for p in _known_candidates() if _valid_game_dir(p)]


def detect_game_dir():
    """Compatibilidade: primeira pasta conhecida válida, ou None."""
    found = detect_known_game_dirs()
    return found[0] if found else None


def _scan_roots():
    """Discos/pastas onde a varredura completa procura."""
    roots = []
    if sys.platform.startswith("win"):
        home = os.path.expanduser("~")
        for first in (home, r"C:\Program Files (x86)",
                      r"C:\Program Files", r"C:\Users"):
            if os.path.isdir(first) and first not in roots:
                roots.append(first)
        for drive in string.ascii_uppercase[2:]:
            root = drive + ":\\"
            if os.path.isdir(root):
                roots.append(root)
    else:
        home = os.path.expanduser("~")
        roots.append(home)
        for base in ("/mnt", "/media", "/run/media", "/opt"):
            try:
                for entry in os.scandir(base):
                    if entry.is_dir(follow_symlinks=False):
                        roots.append(entry.path)
            except OSError:
                pass
    return roots


_PRIORITY_DIRS = ("games", "steam", "steamlibrary", "epic games",
                  "gog games", "heroic", "users", "program files",
                  "program files (x86)", "desktop", "downloads",
                  "documents", "common")


def scan_for_game(roots=None, cancel_event=None, progress_cb=None,
                  max_depth=10, stop_at_first=True):
    """Varredura dos discos atrás da pasta do jogo.

    Rápida por desenho (correção v1.0.2, teste Windows 15/12/2026):
    largura primeiro (pastas rasas antes das profundas), pastas de
    jogos/usuário na frente da fila, sistema/caches pulados e PARA
    no primeiro jogo válido encontrado, em vez de vasculhar o disco
    inteiro atrás de uma segunda instalação. Respeita cancel_event
    e avisa progresso via progress_cb(pasta, n).
    Retorna lista de raízes do jogo encontradas (sem repetir).
    """
    if roots is None:
        roots = _scan_roots()
    results = []
    seen_roots = set()
    visited = 0

    def register(path):
        root = os.path.normpath(_game_root_from(path))
        key = os.path.normcase(root)
        if key not in seen_roots:
            seen_roots.add(key)
            results.append(root)

    for start in roots:
        if cancel_event is not None and cancel_event.is_set():
            break
        if results and stop_at_first:
            break
        if not os.path.isdir(start):
            continue
        queue = deque([(start, 0)])
        while queue:
            if cancel_event is not None and cancel_event.is_set():
                break
            if results and stop_at_first:
                break
            path, depth = queue.popleft()
            visited += 1
            if progress_cb is not None and visited % 200 == 0:
                progress_cb(path, visited)
            try:
                with os.scandir(path) as it:
                    entries = list(it)
            except OSError:
                continue
            filenames = [e.name for e in entries if _safe_is_file(e)]
            if _has_game_markers(filenames):
                register(path)
                continue
            if depth >= max_depth:
                continue
            subdirs = []
            for entry in entries:
                try:
                    if not entry.is_dir(follow_symlinks=False):
                        continue
                except OSError:
                    continue
                name = entry.name
                if name.lower() in _SKIP_DIRS:
                    continue
                if name.startswith("backup-traducao-ptbr-"):
                    continue
                if _is_game_folder_name(name):
                    if _valid_game_dir(entry.path):
                        register(entry.path)
                        if stop_at_first:
                            break
                        continue
                subdirs.append(entry)
            # Pastas onde jogo costuma morar vão para a frente.
            subdirs.sort(key=lambda e: (
                0 if e.name.lower() in _PRIORITY_DIRS else 1,
                e.name.lower()))
            for entry in subdirs:
                queue.append((entry.path, depth + 1))
    return results


def _safe_is_file(entry):
    try:
        return entry.is_file(follow_symlinks=False)
    except OSError:
        return False



# ---------------------------------------------------------------------------
# Opções do jogo (scripts/c3runtime.js)
# ---------------------------------------------------------------------------
# Os valores das opções (Sim/Não e o nome do idioma) moram na tabela de
# textos do motor do jogo, não nos JSON de diálogo. Sem este patch, o
# menu de idioma continua mostrando "Español" mesmo com a tradução
# instalada (bug confirmado no teste Windows de 15/12/2026: o patch
# existia solto, mas não entrava no pacote/launcher). As trocas são
# exatas e únicas no arquivo; "Nao" sem ã porque a fonte do jogo não
# tem esse glifo.
C3RUNTIME_REPLACEMENTS = [
    ('() => "Sí"', '() => "Sim"'),
    ('() => "no"', '() => "Nao"'),
    ('() => "Español"', '() => "Português"'),
]


def find_c3runtime(game_root, found):
    """Acha scripts/c3runtime.js do jogo. Retorna caminho ou None."""
    candidates = [os.path.join(game_root, "scripts", "c3runtime.js")]
    if "data.json" in found:
        base = os.path.dirname(found["data.json"])
        candidates.append(os.path.join(base, "scripts", "c3runtime.js"))
        candidates.append(os.path.join(os.path.dirname(base),
                                       "scripts", "c3runtime.js"))
    for path in candidates:
        if os.path.isfile(path):
            return path
    for dirpath, dirnames, filenames in os.walk(game_root):
        dirnames[:] = [d for d in dirnames
                       if not d.startswith("backup-traducao-ptbr-")]
        if "c3runtime.js" in filenames:
            return os.path.join(dirpath, "c3runtime.js")
    return None


def apply_c3runtime_patch(game_root, found, backup_dir, log):
    """Traduz Sim/Nao/Português nas opções. Retorna True se ok.

    Idempotente: rodar de novo numa instalação já traduzida não
    quebra nada. Faz backup do original em backup/scripts/.
    """
    path = find_c3runtime(game_root, found)
    if not path:
        log("  [aviso] scripts/c3runtime.js não encontrado — o menu de "
            "idioma pode continuar mostrando Español.\n")
        return False
    with open(path, "r", encoding="utf-8", errors="surrogateescape") as fh:
        content = fh.read()
    original = content
    for old, new in C3RUNTIME_REPLACEMENTS:
        if old in content:
            content = content.replace(old, new)
            log("  opção traduzida: " + new + "\n")
        elif new in content:
            log("  opção já estava traduzida: " + new + "\n")
        else:
            log("  [aviso] não achei " + old + " no c3runtime.js — "
                "versão do jogo diferente da testada.\n")
    if content == original:
        return all(new in content for _old, new in C3RUNTIME_REPLACEMENTS)
    backup_scripts = os.path.join(backup_dir, "scripts")
    os.makedirs(backup_scripts, exist_ok=True)
    shutil.copy2(path, os.path.join(backup_scripts, "c3runtime.js"))
    with open(path, "w", encoding="utf-8", errors="surrogateescape") as fh:
        fh.write(content)
    log("  aplicado: scripts/c3runtime.js (menu de idioma em Português)\n")
    return all(new in content for _old, new in C3RUNTIME_REPLACEMENTS)


def make_backup(found, game_root):
    """Copia os arquivos originais para backup-traducao-ptbr-<data-hora>/.

    Retorna o caminho da pasta de backup.
    """
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    backup_dir = os.path.join(game_root, "backup-traducao-ptbr-" + stamp)
    os.makedirs(backup_dir, exist_ok=True)
    for name, path in found.items():
        shutil.copy2(path, os.path.join(backup_dir, name))
    return backup_dir


def find_images_dir(game_root, found):
    """Acha a pasta images/ do jogo (onde moram os sprites do menu).

    Tenta, nesta ordem: images/ na raiz indicada, images/ ao lado do
    data.json, e por fim procura o sprite do menu em qualquer subpasta.
    Retorna o caminho ou None.
    """
    candidates = [os.path.join(game_root, "images")]
    if "data.json" in found:
        candidates.append(os.path.join(os.path.dirname(found["data.json"]), "images"))
    for path in candidates:
        if os.path.isdir(path):
            return path
    for dirpath, dirnames, filenames in os.walk(game_root):
        dirnames[:] = [d for d in dirnames if not d.startswith("backup-traducao-ptbr-")]
        if MENU_IMAGES[0] in filenames:
            return dirpath
    return None


def apply_menu_images(game_root, found, backup_dir, log):
    """Copia as imagens do menu em PT-BR para o jogo, com backup.

    Retorna quantas imagens foram aplicadas. Se a pasta menu-ptbr/ não
    estiver no projeto ou a pasta images/ do jogo não for encontrada,
    avisa no log e retorna 0 — a tradução dos textos não é afetada.
    """
    if not os.path.isdir(MENU_DIR):
        log("  [aviso] pasta menu-ptbr/ não encontrada no projeto — menu não aplicado.\n")
        return 0
    images_dir = find_images_dir(game_root, found)
    if not images_dir:
        log("  [aviso] pasta images/ do jogo não encontrada — menu não aplicado.\n")
        return 0
    applied = 0
    for name in MENU_IMAGES:
        src = os.path.join(MENU_DIR, name)
        if not os.path.exists(src):
            log("  [aviso] imagem do menu faltando no projeto: " + name + "\n")
            continue
        dest = os.path.join(images_dir, name)
        if os.path.exists(dest):
            backup_images = os.path.join(backup_dir, "images")
            os.makedirs(backup_images, exist_ok=True)
            shutil.copy2(dest, os.path.join(backup_images, name))
        shutil.copy2(src, dest)
        log("  menu aplicado: images/" + name + "\n")
        applied += 1
    return applied


# ---------------------------------------------------------------------------
# Exportação embutida (mesma lógica de exportar_limpo.py / exportar_data.py)
# Embutida para o executável funcionar sozinho, sem Python instalado.
# ---------------------------------------------------------------------------
def _ler_csv(caminho):
    with open(caminho, "r", encoding="utf-8-sig", newline="") as f:
        cabecalho = f.readline()
        separador = max(",;\t|", key=cabecalho.count)
        f.seek(0)
        return list(csv.DictReader(f, delimiter=separador))


def _limpar_texto(texto):
    if not isinstance(texto, str):
        return texto
    nfkd = unicodedata.normalize("NFKD", texto)
    return "".join(c for c in nfkd if not unicodedata.combining(c)).upper()


def _injetar_dialogo(data, file_id, novo_texto):
    try:
        indices = [int(i) for i in re.findall(r"\[(\d+)\]", str(file_id))]
        temp = data["data"]
        for i in range(len(indices) - 1):
            temp = temp[indices[i]]
        temp[indices[-1]] = _limpar_texto(novo_texto)
    except Exception:
        pass


def _injetar_data(data, file_id, novo_texto):
    try:
        chaves = re.findall(r"\[(?:'([^']+)'|(\d+))\]", file_id)
        temp = data
        for i in range(len(chaves) - 1):
            chave = chaves[i][0] if chaves[i][0] else int(chaves[i][1])
            temp = temp[chave]
        ultima = chaves[-1][0] if chaves[-1][0] else int(chaves[-1][1])
        temp[ultima] = _limpar_texto(novo_texto)
    except Exception:
        pass


def _exportar(csv_nome, json_nomes, injetar, work_translation, log):
    csv_path = os.path.join(BASE_DIR, csv_nome)
    if not os.path.exists(csv_path):
        log("  [ERRO] planilha não encontrada: " + csv_nome + "\n")
        return False
    linhas = _ler_csv(csv_path)
    ok = True
    for nome in json_nomes:
        caminho = os.path.join(work_translation, nome)
        if not os.path.exists(caminho):
            continue
        with open(caminho, "r", encoding="utf-8") as f:
            json_data = json.load(f)
        contador = 0
        for row in linhas:
            if nome not in (row.get("File_ID") or ""):
                continue
            texto = row.get("Traducao_PTBR") or ""
            if texto != "nan" and texto.strip() != "":
                injetar(json_data, row["File_ID"], texto)
                contador += 1
        with open(caminho, "w", encoding="utf-8") as f:
            json.dump(json_data, f, ensure_ascii=False, indent="\t")
        log("  ✅ " + nome + " traduzido (" + str(contador) + " linhas)\n")
    return ok


def run_export(work_translation, log):
    """Gera os arquivos traduzidos na pasta de trabalho temporária."""
    ok = _exportar(
        "TRABALHO_BASE_ESPANHOL.csv", PRETRANSLATED,
        _injetar_dialogo, work_translation, log,
    )
    ok = _exportar(
        "TRABALHO_DATA.csv", GENERATED,
        _injetar_data, work_translation, log,
    ) and ok
    return ok


def apply_patch(game_root, log):
    """Aplica a tradução na pasta do jogo. Retorna (ok, mensagem)."""
    found = find_game_files(game_root)
    missing = [n for n in REQUIRED_FILES if n not in found]
    if missing:
        return False, "Não encontrei estes arquivos na pasta: " + ", ".join(missing) + \
            "\nConfira se a pasta é a do jogo instalado."

    log("Arquivos encontrados:\n")
    for name in NEEDED_FILES:
        if name in found:
            log("  " + name + " -> " + found[name] + "\n")
        else:
            log("  " + name + " -> não existe nesta versão do jogo, seguindo sem ele\n")

    backup_dir = make_backup(found, game_root)
    log("Backup dos originais em:\n  " + backup_dir + "\n")

    # Pasta de trabalho temporária: diálogos traduzidos do projeto +
    # data.json/data_fix.json originais do jogo, para gerar o patch
    # sem escrever dentro do programa/pacote.
    work_dir = tempfile.mkdtemp(prefix="ufs-ptbr-")
    work_translation = os.path.join(work_dir, "Translation")
    os.makedirs(work_translation)
    try:
        for name in PRETRANSLATED:
            shutil.copy2(os.path.join(TRANSLATION_DIR, name),
                         os.path.join(work_translation, name))
        for name in GENERATED:
            if name in found:
                shutil.copy2(found[name], os.path.join(work_translation, name))

        if not run_export(work_translation, log):
            return False, "A exportação falhou. Os originais estão salvos no backup e nada foi alterado no jogo."

        # Copia os arquivos traduzidos gerados para os lugares originais
        for name in NEEDED_FILES:
            if name not in found:
                continue
            src = os.path.join(work_translation, name)
            if not os.path.exists(src):
                return False, "Arquivo traduzido não foi gerado: " + name
            shutil.copy2(src, found[name])
            log("  aplicado: " + name + "\n")
    finally:
        shutil.rmtree(work_dir, ignore_errors=True)

    # Valores das opções (Sim/Nao e o nome Português no menu de idioma)
    apply_c3runtime_patch(game_root, found, backup_dir, log)

    # Menu e opções são imagens: aplica as versões PT-BR junto
    menu_applied = apply_menu_images(game_root, found, backup_dir, log)
    if menu_applied:
        log("Menu em português aplicado (" + str(menu_applied) + " imagens).\n")

    return True, "Tradução aplicada com sucesso!\nBackup dos originais em: " + backup_dir


def restore_backup(backup_dir, game_root, log):
    """Restaura os arquivos originais a partir de uma pasta de backup."""
    restored = []
    for name in NEEDED_FILES:
        src = os.path.join(backup_dir, name)
        if not os.path.exists(src):
            continue
        found = find_game_files(game_root)
        dest = found.get(name)
        if dest:
            shutil.copy2(src, dest)
            restored.append(name)
    # c3runtime.js original, se o backup tiver
    backup_c3 = os.path.join(backup_dir, "scripts", "c3runtime.js")
    if os.path.exists(backup_c3):
        dest_c3 = find_c3runtime(game_root, find_game_files(game_root))
        if dest_c3:
            shutil.copy2(backup_c3, dest_c3)
            restored.append("scripts/c3runtime.js")
    # Imagens do menu originais, se o backup tiver
    backup_images = os.path.join(backup_dir, "images")
    if os.path.isdir(backup_images):
        images_dir = find_images_dir(game_root, find_game_files(game_root))
        if images_dir:
            for name in MENU_IMAGES:
                src = os.path.join(backup_images, name)
                if os.path.exists(src):
                    shutil.copy2(src, os.path.join(images_dir, name))
                    restored.append("images/" + name)
    return restored


# ---------------------------------------------------------------------------
# Interface gráfica
# ---------------------------------------------------------------------------
CREDITS = """Universe for Sale — Tradução PT-BR

Projeto de fã, sem fins lucrativos, feito para a comunidade brasileira.

Tradução:
  Douglas Smolareck Vieira (DouglasSVieira no GitHub)
  A tradução inteira foi feita por ele.

Revisão e montagem do programa, com ajuda de IA:
  Muse (Chiclete)

O jogo já foi distribuído de graça na Epic Games — se puder, compre e apoie os desenvolvedores (Tmesis Studio).
Se você gostou do jogo, apoie os desenvolvedores (Tmesis Studio) e compre-o.

MUITO OBRIGADO por baixar este projeto!
A tradução só existe porque tem gente que joga, lê e compartilha.
"""

PROCESSO_URL = "https://github.com/DouglasSVieira/Universe-for-Sale-PTBR-Translation/blob/main/PROCESSO.md"


class Launcher(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title(PROJECT_NAME + " — Launcher v" + PROJECT_VERSION)
        self.geometry("640x560")
        self.game_root = tk.StringVar()
        self.backup_dir = None
        self._scan_cancel = None
        self._scan_queue = None
        self._scan_win = None
        self._build()
        # Ao abrir, já procura o jogo sozinho: lugares conhecidos
        # primeiro e, se não achar, varredura completa com progresso.
        self.after(400, self._detect)

    def _build(self):
        pad = {"padx": 10, "pady": 5}

        tk.Label(self, text=PROJECT_NAME, font=("Segoe UI", 14, "bold")).pack(**pad)
        tk.Label(
            self,
            text="Tradução de fã do Universe for Sale para Português Brasileiro.\nO programa procura este jogo específico no seu PC.\nO jogo já foi dado de graça na Epic — se puder, compre e apoie os desenvolvedores. O launcher não verifica como você conseguiu o jogo.",
            justify="center",
        ).pack(**pad)

        frame = tk.Frame(self)
        frame.pack(fill="x", **pad)
        tk.Label(frame, text="Pasta do jogo:").pack(side="left")
        tk.Entry(frame, textvariable=self.game_root).pack(side="left", fill="x", expand=True, padx=5)
        tk.Button(frame, text="Procurar...", command=self._browse).pack(side="left")

        btns = tk.Frame(self)
        btns.pack(fill="x", **pad)
        tk.Button(btns, text="Detectar automaticamente", command=self._detect).pack(side="left", padx=3)
        tk.Button(btns, text="APLICAR TRADUÇÃO", command=self._apply, font=("Segoe UI", 10, "bold")).pack(side="left", padx=3)
        tk.Button(btns, text="Restaurar backup", command=self._restore).pack(side="left", padx=3)

        self.log = scrolledtext.ScrolledText(self, height=16, state="disabled")
        self.log.pack(fill="both", expand=True, **pad)

        bottom = tk.Frame(self)
        bottom.pack(fill="x", **pad)
        tk.Button(bottom, text="Créditos", command=self._credits).pack(side="left", padx=3)
        tk.Button(bottom, text="Ver o processo completo", command=self._process).pack(side="left", padx=3)
        tk.Button(bottom, text="Doar com Pix (opcional)", command=self._pix).pack(side="left", padx=3)

        self._log("Escolha a pasta do jogo instalado e clique em APLICAR TRADUÇÃO.\n")
        self._log("O launcher faz backup dos arquivos originais antes de qualquer mudança.\n")
        self._log("Depois de aplicar, abra o jogo e selecione Português nas opções (antes de instalar, essa opção se chama Español).\n")

    def _log(self, text):
        self.log.configure(state="normal")
        self.log.insert("end", text)
        self.log.see("end")
        self.log.configure(state="disabled")
        self.update_idletasks()

    def _browse(self):
        path = filedialog.askdirectory(title="Escolha a pasta do jogo instalado")
        if path:
            self.game_root.set(path)
            self._check(path)

    def _detect(self):
        """Procura o jogo: lugares conhecidos e depois os discos."""
        if self._scan_win is not None:
            return  # já está procurando
        known = detect_known_game_dirs()
        if len(known) == 1:
            self._use_game_dir(known[0], "Jogo encontrado em: ")
            return
        if len(known) > 1:
            self._pick_game_dir(known)
            return
        self._start_full_scan()

    def _use_game_dir(self, path, prefix="Pasta do jogo: "):
        self.game_root.set(path)
        self._log(prefix + path + "\n")
        self._check(path)

    def _start_full_scan(self):
        """Varredura completa em thread, com progresso e cancelar."""
        self._scan_cancel = threading.Event()
        self._scan_queue = queue.Queue()
        cancel = self._scan_cancel
        result_queue = self._scan_queue

        win = tk.Toplevel(self)
        win.title("Procurando o jogo")
        win.geometry("440x190")
        win.configure(bg="#1e1e2e")
        win.transient(self)
        self._scan_win = win
        tk.Label(
            win, text="Procurando o Universe for Sale no seu PC...",
            font=("Segoe UI", 13, "bold"), bg="#1e1e2e", fg="#f5f5f5",
        ).pack(pady=(16, 4))
        tk.Label(
            win,
            text="Estou procurando este jogo nos discos para você não precisar\n"
                 "procurar pasta por pasta. Pode demorar um pouco.",
            bg="#1e1e2e", fg="#cccccc", justify="center",
        ).pack(pady=2)
        bar = ttk.Progressbar(win, mode="indeterminate", length=360)
        bar.pack(pady=10)
        bar.start(12)
        status = tk.Label(win, text="", bg="#1e1e2e", fg="#9a9ab0",
                          font=("Segoe UI", 8))
        status.pack(pady=2)
        tk.Button(win, text="Cancelar", command=self._cancel_scan).pack(pady=8)
        win.protocol("WM_DELETE_WINDOW", self._cancel_scan)
        self._scan_status = status
        self._log("Procurando o jogo nos discos...\n")

        def progress(path, count):
            result_queue.put(("progress", path, count))

        def worker():
            try:
                found = scan_for_game(cancel_event=cancel,
                                      progress_cb=progress)
                result_queue.put(("done", found, cancel.is_set()))
            except Exception as exc:  # noqa: BLE001
                result_queue.put(("error", str(exc), False))

        threading.Thread(target=worker, daemon=True).start()
        self.after(120, self._poll_scan)

    def _cancel_scan(self):
        if self._scan_cancel is not None:
            self._scan_cancel.set()

    def _poll_scan(self):
        if self._scan_queue is None:
            return
        try:
            while True:
                kind, payload, extra = self._scan_queue.get_nowait()
                if kind == "progress":
                    if self._scan_win is not None:
                        shown = payload
                        if len(shown) > 58:
                            shown = "..." + shown[-55:]
                        self._scan_status.configure(
                            text="Vasculhando: " + shown)
                elif kind == "done":
                    self._finish_scan(payload, cancelled=extra)
                    return
                elif kind == "error":
                    self._finish_scan([], cancelled=False, error=payload)
                    return
        except queue.Empty:
            pass
        self.after(120, self._poll_scan)

    def _finish_scan(self, found, cancelled=False, error=None):
        if self._scan_win is not None:
            self._scan_win.destroy()
            self._scan_win = None
        self._scan_queue = None
        self._scan_cancel = None
        if cancelled:
            self._log("Busca cancelada. Use o botão Procurar... "
                      "para escolher a pasta na mão.\n")
            return
        if error:
            self._log("Erro na busca automática: " + error + "\n")
        if len(found) == 1:
            self._use_game_dir(found[0], "Jogo encontrado em: ")
        elif len(found) > 1:
            self._log("Achei o jogo em mais de um lugar.\n")
            self._pick_game_dir(found)
        else:
            self._log("Não encontrei o jogo nos discos.\n")
            if messagebox.askyesno(
                "Não encontrei",
                "Vasculhei os discos e não achei o Universe for Sale.\n\n"
                "Quer escolher a pasta do jogo manualmente?",
            ):
                self._browse()

    def _pick_game_dir(self, options):
        """Mais de uma instalação: o jogador escolhe qual usar."""
        win = tk.Toplevel(self)
        win.title("Achei mais de um jogo")
        win.geometry("560x300")
        win.configure(bg="#1e1e2e")
        win.transient(self)
        tk.Label(
            win, text="Achei o jogo em mais de um lugar. Qual usar?",
            font=("Segoe UI", 12, "bold"), bg="#1e1e2e", fg="#f5f5f5",
        ).pack(pady=10)
        listbox = tk.Listbox(win, height=8, bg="#2a2a3e", fg="#f5f5f5",
                             selectbackground="#4a4a6e")
        listbox.pack(fill="both", expand=True, padx=12, pady=4)
        for option in options:
            listbox.insert("end", option)
        listbox.selection_set(0)

        def choose(_event=None):
            selection = listbox.curselection()
            if selection:
                chosen = options[selection[0]]
                win.destroy()
                self._use_game_dir(chosen, "Jogo escolhido: ")

        listbox.bind("<Double-Button-1>", choose)
        tk.Button(win, text="Usar esta pasta", command=choose).pack(pady=8)

    def _check(self, path):
        found = find_game_files(path)
        if not found:
            self._log("Nenhum arquivo do jogo encontrado nessa pasta.\n")
            return
        self._log("Arquivos encontrados nessa pasta:\n")
        for name in NEEDED_FILES:
            self._log(("  [OK] " if name in found else "  [falta] ") + name + "\n")

    def _apply(self):
        root = self.game_root.get().strip()
        if not root or not os.path.isdir(root):
            messagebox.showwarning("Pasta inválida", "Escolha a pasta do jogo instalado primeiro.")
            return
        self._log("\n=== Aplicando tradução ===\n")
        try:
            ok, msg = apply_patch(root, self._log)
        except Exception as exc:  # noqa: BLE001 - mostrar qualquer erro ao jogador
            messagebox.showerror("Erro", "Algo deu errado:\n" + str(exc))
            return
        self._log("\n" + msg + "\n")
        if ok:
            messagebox.showinfo("Pronto!", msg + "\n\nAbra o jogo e, nas opções, selecione Português.\n(Antes de instalar essa opção se chamava Español; agora ela virou Português. Se o jogo já estava em Español, já está no idioma certo.)\nBom jogo!")
            self._credits()
        else:
            messagebox.showwarning("Não foi possível aplicar", msg)

    def _restore(self):
        root = self.game_root.get().strip()
        if not root or not os.path.isdir(root):
            messagebox.showwarning("Pasta inválida", "Escolha a pasta do jogo instalado primeiro.")
            return
        backups = sorted(
            (d for d in os.listdir(root) if d.startswith("backup-traducao-ptbr-")),
            reverse=True,
        )
        if not backups:
            messagebox.showinfo("Sem backup", "Não há pasta de backup nessa pasta do jogo.")
            return
        backup_dir = os.path.join(root, backups[0])
        restored = restore_backup(backup_dir, root, self._log)
        if restored:
            self._log("Originais restaurados de " + backup_dir + ": " + ", ".join(restored) + "\n")
            messagebox.showinfo("Restaurado", "Arquivos originais restaurados:\n" + ", ".join(restored))
        else:
            messagebox.showwarning("Nada restaurado", "Não consegui restaurar a partir desse backup.")

    def _credits(self):
        win = tk.Toplevel(self)
        win.title("Créditos — " + PROJECT_NAME)
        win.geometry("560x430")
        text = scrolledtext.ScrolledText(win, wrap="word")
        text.pack(fill="both", expand=True, padx=10, pady=10)
        text.insert("1.0", CREDITS)
        text.configure(state="disabled")
        tk.Button(win, text="Doar com Pix (opcional)", command=self._pix).pack(pady=5)
        tk.Button(win, text="Fechar", command=win.destroy).pack(pady=5)

    def _pix(self):
        """Janela de doação: QR Code para escanear + botão de copiar.

        Ninguém precisa digitar a chave: ou aponta a câmera do app do
        banco para o QR, ou clica em copiar e cola no banco.
        """
        if not PIX_KEY:
            messagebox.showinfo(
                "Pix",
                "A chave Pix ainda não foi configurada nesta versão.\n"
                "A doação é opcional — o projeto é gratuito e sempre será.",
            )
            return
        win = tk.Toplevel(self)
        win.title("Doar com Pix (opcional)")
        win.geometry("400x560")
        win.configure(bg="#1e1e2e")
        win.transient(self)
        tk.Label(
            win, text="Doar com Pix (opcional)",
            font=("Segoe UI", 15, "bold"), bg="#1e1e2e", fg="#f5f5f5",
        ).pack(pady=(16, 4))
        tk.Label(
            win,
            text="Aponte a câmera do app do banco para o QR Code\n"
                 "ou copie a chave. Qualquer valor ajuda. Obrigado!",
            bg="#1e1e2e", fg="#cccccc", justify="center",
        ).pack(pady=4)
        # QR embutido (PNG em base64); fundo branco para escanear fácil.
        qr_image = tk.PhotoImage(data=base64.b64decode(PIX_QR_PNG_B64))
        qr_image = qr_image.subsample(2, 2)
        win._qr_image = qr_image  # manter referência viva
        tk.Label(win, image=qr_image, bg="#ffffff",
                 padx=10, pady=10).pack(pady=10)
        tk.Label(
            win, text="DOUGLAS S VIEIRA — chave aleatória ••••"
                      + PIX_KEY[-4:],
            bg="#1e1e2e", fg="#9a9ab0", font=("Segoe UI", 9),
        ).pack(pady=2)

        copy_btn = tk.Button(
            win, text="Copiar chave Pix",
            font=("Segoe UI", 12, "bold"), width=26,
        )
        copy_btn.pack(pady=(12, 4))
        code_btn = tk.Button(
            win, text="Copiar código Pix (copia e cola)", width=26,
        )
        code_btn.pack(pady=4)

        def copy_value(value, button, label):
            self.clipboard_clear()
            self.clipboard_append(value)
            self.update()  # garante que a cópia fica no sistema
            button.configure(text="Copiado! ✓")
            win.after(2000, lambda: button.configure(text=label))

        copy_btn.configure(
            command=lambda: copy_value(PIX_KEY, copy_btn,
                                       "Copiar chave Pix"))
        code_btn.configure(
            command=lambda: copy_value(
                PIX_COPIA_E_COLA, code_btn,
                "Copiar código Pix (copia e cola)"))
        tk.Label(
            win, text="O projeto é gratuito e sempre será. 💙",
            bg="#1e1e2e", fg="#cccccc",
        ).pack(pady=10)
        tk.Button(win, text="Fechar", command=win.destroy).pack(pady=4)

    def _process(self):
        import webbrowser
        if not webbrowser.open(PROCESSO_URL):
            messagebox.showinfo(
                "Processo",
                "Não consegui abrir o navegador.\n"
                "Veja o processo completo em:\n" + PROCESSO_URL)


if __name__ == "__main__":
    if not os.path.isdir(TRANSLATION_DIR):
        messagebox.showerror(
            "Projeto incompleto",
            "Não achei os arquivos da tradução.\n"
            "Baixe o pacote completo de novo e abra o programa de dentro dele.",
        )
        sys.exit(1)
    Launcher().mainloop()
