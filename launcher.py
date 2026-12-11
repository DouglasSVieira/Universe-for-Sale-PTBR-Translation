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
  - precisa ter o Python 3 instalado (https://www.python.org)
  - o jogo instalado (a tradução não verifica como você conseguiu o jogo;
    se puder, compre para apoiar os desenvolvedores)
  - rode com:  python launcher.py
  - ou clique duas vezes no arquivo (se o Python estiver associado a .py)

Como empacotar (para o mantenedor):
  - o launcher vive na raiz do projeto, junto das planilhas, dos scripts
    e da pasta Translation/
  - o release para download é o projeto inteiro zipado

TODO do mantenedor:
  - preencher PIX_KEY com a chave Pix para doações (opcional)
"""

import os
import re
import shutil
import subprocess
import sys
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
from datetime import datetime

# ---------------------------------------------------------------------------
# Configuração — o mantenedor edita aqui
# ---------------------------------------------------------------------------
PIX_KEY = "3dcc0edc-872a-4435-b6c1-6ce62b93a08c"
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

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TRANSLATION_DIR = os.path.join(BASE_DIR, "Translation")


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


def run_export_scripts(log):
    """Roda os scripts de exportação do projeto.

    Os scripts esperam os arquivos data.json/data_fix.json originais
    dentro de Translation/. Retorna True se os dois rodaram sem erro.
    """
    ok = True
    for script in ("exportar_limpo.py", "exportar_data.py"):
        path = os.path.join(BASE_DIR, script)
        if not os.path.exists(path):
            log("  [ERRO] script não encontrado: " + script + "\n")
            return False
        log("  rodando " + script + "...\n")
        proc = subprocess.run(
            [sys.executable, path],
            cwd=BASE_DIR,
            capture_output=True,
            text=True,
        )
        if proc.stdout:
            log("  " + proc.stdout.strip().replace("\n", "\n  ") + "\n")
        # Os scripts de exportação imprimem o erro e saem com código 0,
        # então o sucesso é confirmado pelo "✅" na saída — não pelo returncode.
        if proc.returncode != 0 or "✅" not in (proc.stdout or ""):
            log("  [ERRO] " + script + " não concluiu a exportação.\n")
            if proc.stderr:
                log("  " + proc.stderr.strip() + "\n")
            ok = False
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

    # Os data.json originais precisam estar em Translation/ para o exportador
    for name in GENERATED:
        if name in found:
            shutil.copy2(found[name], os.path.join(TRANSLATION_DIR, name))
    log("Originais copiados para Translation/ para gerar o patch...\n")

    if not run_export_scripts(log):
        return False, "A exportação falhou. Os originais estão salvos no backup e nada foi alterado no jogo."

    # Copia os arquivos traduzidos gerados para os lugares originais
    for name in NEEDED_FILES:
        if name not in found:
            continue
        src = os.path.join(TRANSLATION_DIR, name)
        if not os.path.exists(src):
            return False, "Arquivo traduzido não foi gerado: " + name
        shutil.copy2(src, found[name])
        log("  aplicado: " + name + "\n")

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
            "Não achei a pasta Translation/ ao lado do launcher.\n"
            "Baixe o projeto completo e rode o launcher de dentro dele.",
        )
        sys.exit(1)
    Launcher().mainloop()
