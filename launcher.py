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

import csv
import json
import os
import re
import shutil
import sys
import tempfile
import unicodedata
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
from datetime import datetime

# ---------------------------------------------------------------------------
# Configuração — o mantenedor edita aqui
# ---------------------------------------------------------------------------
PIX_KEY = "3dcc0edc-872a-4435-b6c1-6ce62b93a08c"  # chave aleatoria do mantenedor (doacao opcional)
PROJECT_NAME = "Universe for Sale — Tradução PT-BR"
PROJECT_VERSION = "1.0"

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


def detect_game_dir():
    """Tenta adivinhar onde o jogo está instalado (Steam / Epic / Heroic).

    Retorna o primeiro caminho que contenha ao menos um dos arquivos
    do patch, ou None se não achar nada.
    """
    home = os.path.expanduser("~")
    candidates = []
    if sys.platform.startswith("win"):
        for drive in ("C:", "D:", "E:"):
            candidates += [
                os.path.join(drive, "Program Files (x86)", "Steam", "steamapps", "common", "Universe for Sale"),
                os.path.join(drive, "Program Files", "Steam", "steamapps", "common", "Universe for Sale"),
                os.path.join(drive, "Program Files", "Epic Games", "Universe for Sale"),
                os.path.join(drive, "Epic Games", "Universe for Sale"),
            ]
    else:
        candidates += [
            os.path.join(home, ".local", "share", "Steam", "steamapps", "common", "Universe for Sale"),
            os.path.join(home, ".steam", "steam", "steamapps", "common", "Universe for Sale"),
            os.path.join(home, "Games", "Heroic", "Universe for Sale"),
            os.path.join(home, "Games", "Universe for Sale"),
        ]
    for path in candidates:
        if os.path.isdir(path) and find_game_files(path):
            return path
    return None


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

Tradução, ferramentas e liderança do projeto:
  DouglasSVieira

Revisão e QC assistidos por IA:
  Muse (Chiclete)

O jogo já foi distribuído de graça na Epic Games — se puder, compre e apoie os desenvolvedores (Tmesis Studio).
Se você gostou do jogo, apoie os desenvolvedores (Tmesis Studio) e compre-o.

MUITO OBRIGADO por baixar este projeto!
A tradução só existe porque tem gente que joga, lê e compartilha.
"""

PROCESSO_FILE = os.path.join(BASE_DIR, "PROCESSO.md")


class Launcher(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title(PROJECT_NAME + " — Launcher v" + PROJECT_VERSION)
        self.geometry("640x560")
        self.game_root = tk.StringVar()
        self.backup_dir = None
        self._build()

    def _build(self):
        pad = {"padx": 10, "pady": 5}

        tk.Label(self, text=PROJECT_NAME, font=("Segoe UI", 14, "bold")).pack(**pad)
        tk.Label(
            self,
            text="Tradução de fã para Português Brasileiro.\nO jogo já foi dado de graça na Epic — se puder, compre e apoie os desenvolvedores. O launcher não verifica como você conseguiu o jogo.",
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
        path = detect_game_dir()
        if path:
            self.game_root.set(path)
            self._log("Jogo encontrado em: " + path + "\n")
            self._check(path)
        else:
            messagebox.showinfo(
                "Não encontrei",
                "Não achei o jogo nos lugares comuns.\nUse o botão Procurar e escolha a pasta manualmente.",
            )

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
            messagebox.showinfo("Pronto!", msg + "\n\nAbra o jogo com o idioma em espanhol e bom jogo!")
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
        if not PIX_KEY:
            messagebox.showinfo(
                "Pix",
                "A chave Pix ainda não foi configurada nesta versão.\n"
                "A doação é opcional — o projeto é gratuito e sempre será.",
            )
            return
        self.clipboard_clear()
        self.clipboard_append(PIX_KEY)
        messagebox.showinfo(
            "Pix copiado",
            "Chave Pix copiada:\n" + PIX_KEY + "\n\nMuito obrigado por ajudar o projeto!",
        )

    def _process(self):
        if os.path.exists(PROCESSO_FILE):
            import webbrowser
            webbrowser.open("file://" + PROCESSO_FILE)
        else:
            messagebox.showinfo("Processo", "O arquivo PROCESSO.md não está junto do launcher.")


if __name__ == "__main__":
    if not os.path.isdir(TRANSLATION_DIR):
        messagebox.showerror(
            "Projeto incompleto",
            "Não achei os arquivos da tradução.\n"
            "Baixe o pacote completo de novo e abra o programa de dentro dele.",
        )
        sys.exit(1)
    Launcher().mainloop()
