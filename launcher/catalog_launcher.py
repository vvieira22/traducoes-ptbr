# -*- coding: utf-8 -*-
"""
Protótipo de launcher do catálogo Traduções PT-BR.

- Lê catalog.json (local ou raw do GitHub).
- Detecta jogos da Steam instalados.
- Mostra quais têm tradução disponível.
- Baixa o instalador, confere SHA-256 e executa o Setup.

Este é um protótipo: revise antes de distribuir.
"""
import os, sys, json, re, hashlib, tempfile, subprocess, ctypes, threading, queue
import tkinter as tk
from tkinter import ttk, messagebox
import urllib.request

CATALOG_URL = "https://raw.githubusercontent.com/vvieira22/traducoes-ptbr/main/catalog.json"
LOCAL_CATALOG = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "catalog.json")

BG = "#0b0d12"; PANEL = "#121620"; FG = "#eef1f7"; MUTED = "#9aa3b2"; ACCENT = "#e63946"; ACCENT2 = "#ff6b76"


def load_catalog():
    try:
        with urllib.request.urlopen(CATALOG_URL, timeout=15) as r:
            return json.loads(r.read().decode("utf-8"))
    except Exception:
        if os.path.isfile(LOCAL_CATALOG):
            return json.load(open(LOCAL_CATALOG, encoding="utf-8"))
        raise


def steam_roots():
    roots = []
    for p in (r"C:\Program Files (x86)\Steam", r"C:\Program Files\Steam"):
        roots.append(p)
    for p in roots[:]:
        vdf = os.path.join(p, "steamapps", "libraryfolders.vdf")
        if os.path.isfile(vdf):
            try:
                txt = open(vdf, encoding="utf-8", errors="ignore").read()
                for m in re.finditer(r'"path"\s+"([^"]+)"', txt):
                    roots.append(m.group(1).replace("\\\\", "\\"))
            except Exception:
                pass
    seen = []
    for r in roots:
        r = os.path.normpath(r)
        if r not in seen:
            seen.append(r)
    return seen


def detect_steam_games():
    """Retorna {appid: {'name':..., 'path':...}} dos jogos Steam instalados."""
    games = {}
    for root in steam_roots():
        apps = os.path.join(root, "steamapps")
        if not os.path.isdir(apps):
            continue
        for fn in os.listdir(apps):
            if not (fn.startswith("appmanifest_") and fn.endswith(".acf")):
                continue
            try:
                txt = open(os.path.join(apps, fn), encoding="utf-8", errors="ignore").read()
                appid = re.search(r'"appid"\s+"(\d+)"', txt)
                name = re.search(r'"name"\s+"([^"]+)"', txt)
                folder = re.search(r'"installdir"\s+"([^"]+)"', txt)
                if not appid:
                    continue
                appid = int(appid.group(1))
                path = os.path.join(apps, "common", folder.group(1)) if folder else ""
                games[appid] = {"name": name.group(1) if name else str(appid), "path": path}
            except Exception:
                pass
    return games


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest().upper()


def download(url, dest, progress=None):
    req = urllib.request.Request(url, headers={"User-Agent": "traducoes-ptbr-launcher"})
    with urllib.request.urlopen(req, timeout=60) as r, open(dest, "wb") as f:
        total = int(r.headers.get("Content-Length") or 0)
        done = 0
        while True:
            chunk = r.read(1024 * 256)
            if not chunk:
                break
            f.write(chunk)
            done += len(chunk)
            if progress:
                progress(done, total)


class App:
    def __init__(self, root):
        self.root = root
        self.catalog = load_catalog()
        self.games = self.catalog.get("games", [])
        self.installed = detect_steam_games()
        self.selected = None
        self.q = queue.Queue()

        root.title("Traduções PT-BR — Launcher (protótipo)")
        root.geometry("900x600")
        root.configure(bg=BG)
        style = ttk.Style(root)
        try:
            style.theme_use("clam")
        except Exception:
            pass
        style.configure(".", background=BG, foreground=FG, fieldbackground=PANEL, bordercolor=ACCENT)
        style.configure("TFrame", background=BG)
        style.configure("TLabel", background=BG, foreground=FG)
        style.configure("Muted.TLabel", background=BG, foreground=MUTED)
        style.configure("TButton", background=PANEL, foreground=FG, bordercolor=ACCENT, padding=(8, 5))
        style.map("TButton", background=[("active", ACCENT)], foreground=[("active", "#fff")])
        style.configure("Accent.TButton", background=ACCENT, foreground="#fff", bordercolor=ACCENT)
        style.configure("Treeview", background=PANEL, fieldbackground=PANEL, foreground=FG, rowheight=26)
        style.configure("Treeview.Heading", background=PANEL, foreground=FG)

        top = ttk.Frame(root, padding=14)
        top.pack(fill="x")
        tk.Label(top, text="TRADUÇÕES PT-BR", font=("Segoe UI", 18, "bold"),
                 fg=ACCENT2, bg=BG).pack(side="left")
        tk.Label(top, text="launcher (protótipo)", font=("Segoe UI", 9),
                 fg=MUTED, bg=BG).pack(side="left", padx=(10, 0))

        search = ttk.Frame(root, padding=(14, 0, 14, 10))
        search.pack(fill="x")
        self.query = tk.StringVar()
        ttk.Entry(search, textvariable=self.query).pack(side="left", fill="x", expand=True)
        ttk.Button(search, text="Atualizar", command=self.reload).pack(side="left", padx=(8, 0))

        body = ttk.Frame(root, padding=(14, 0, 14, 14))
        body.pack(fill="both", expand=True)

        left = ttk.Frame(body)
        left.pack(side="left", fill="both", expand=True)
        self.tree = ttk.Treeview(left, columns=("game", "appid", "version", "status"), show="headings")
        for c, t, w in (("game", "Jogo", 260), ("appid", "AppID", 80), ("version", "Versão", 80), ("status", "Status", 110)):
            self.tree.heading(c, text=t)
            self.tree.column(c, width=w, anchor="w")
        self.tree.pack(fill="both", expand=True)
        self.tree.bind("<<TreeviewSelect>>", self.on_select)

        right = ttk.Frame(body, width=320)
        right.pack(side="left", fill="y", padx=(14, 0))
        right.pack_propagate(False)
        self.detail = tk.Text(right, height=16, wrap="word", bg=PANEL, fg=FG,
                              relief="flat", font=("Segoe UI", 9))
        self.detail.pack(fill="both", expand=True)
        self.detail.config(state="disabled")
        self.btn_install = ttk.Button(right, text="Baixar e instalar", style="Accent.TButton",
                                      command=self.install, state="disabled")
        self.btn_install.pack(fill="x", pady=(8, 0))
        ttk.Button(right, text="Abrir release", command=self.open_release).pack(fill="x", pady=(6, 0))

        self.status = ttk.Label(root, text="Pronto.", style="Muted.TLabel", padding=(14, 0, 14, 10))
        self.status.pack(fill="x")

        self.query.trace_add("write", lambda *a: self.render())
        self.render()
        self.root.after(100, self.poll)

    def reload(self):
        try:
            self.catalog = load_catalog()
            self.games = self.catalog.get("games", [])
            self.installed = detect_steam_games()
            self.render()
            self.status.config(text="Catálogo atualizado.")
        except Exception as e:
            self.status.config(text="Falha ao atualizar: %s" % e)

    def row_values(self, g):
        inst = self.installed.get(int(g.get("steam_appid", -1)))
        status = "Instalado" if inst else "Não instalado"
        return (g.get("name", ""), g.get("steam_appid", ""), g.get("version", ""), status)

    def render(self):
        term = self.query.get().strip().lower()
        self.tree.delete(*self.tree.get_children())
        for g in self.games:
            hay = " ".join(str(g.get(k, "")) for k in ("name", "steam_appid", "version", "summary", "credits")).lower()
            if term and term not in hay:
                continue
            self.tree.insert("", "end", iid=g.get("id", g.get("name", "")), values=self.row_values(g))

    def on_select(self, _=None):
        sel = self.tree.selection()
        if not sel:
            return
        gid = sel[0]
        self.selected = next((g for g in self.games if g.get("id") == gid), None)
        if not self.selected:
            return
        g = self.selected
        inst = self.installed.get(int(g.get("steam_appid", -1)))
        txt = []
        txt.append(g.get("name", ""))
        txt.append("AppID: %s   Build: %s   v%s" % (g.get("steam_appid"), g.get("build"), g.get("version")))
        txt.append("")
        txt.append(g.get("summary", ""))
        txt.append("")
        txt.append("Instalado em: " + (inst["path"] if inst else "não encontrado"))
        txt.append("")
        txt.append("Créditos: " + g.get("credits", ""))
        txt.append("")
        txt.append("SHA-256 do instalador:\n" + g.get("installer", {}).get("sha256", ""))
        txt.append("")
        txt.append("O launcher baixa apenas o instalador oficial do catálogo, confere o SHA-256 e abre o Setup.")
        self.detail.config(state="normal")
        self.detail.delete("1.0", "end")
        self.detail.insert("1.0", "\n".join(txt))
        self.detail.config(state="disabled")
        self.btn_install.config(state="normal" if g.get("installer", {}).get("url") else "disabled")

    def open_release(self):
        if not self.selected:
            return
        url = self.selected.get("installer", {}).get("url", "")
        if url:
            import webbrowser
            webbrowser.open(url)

    def install(self):
        g = self.selected
        if not g:
            return
        inst = g.get("installer", {})
        url, want = inst.get("url"), (inst.get("sha256") or "").upper()
        if not url or not want:
            messagebox.showerror("Launcher", "Entrada sem URL/hash de instalador.")
            return
        if not messagebox.askyesno("Launcher", "Baixar e abrir o instalador de %s?\n\nO SHA-256 será conferido." % g.get("name")):
            return
        self.btn_install.config(state="disabled")
        self.status.config(text="Baixando instalador...")

        def worker():
            try:
                fd, path = tempfile.mkstemp(prefix="traducao_", suffix=".exe")
                os.close(fd)
                download(url, path, progress=lambda d, t: self.q.put(("progress", (d, t))))
                got = sha256_file(path)
                if got != want:
                    os.remove(path)
                    raise RuntimeError("SHA-256 não confere.\nEsperado: %s\nObtido: %s" % (want, got))
                self.q.put(("status", "SHA-256 OK. Abrindo Setup..."))
                ctypes.windll.shell32.ShellExecuteW(None, "runas", path, "", None, 1)
                self.q.put(("done", "Setup aberto. Siga o assistente."))
            except Exception as e:
                self.q.put(("error", str(e)))

        threading.Thread(target=worker, daemon=True).start()

    def poll(self):
        try:
            while True:
                kind, val = self.q.get_nowait()
                if kind == "progress":
                    d, t = val
                    self.status.config(text="Baixando... %d/%d" % (d, t) if t else "Baixando...")
                elif kind == "status":
                    self.status.config(text=val)
                elif kind == "done":
                    self.status.config(text=val)
                    self.btn_install.config(state="normal")
                elif kind == "error":
                    self.status.config(text="Erro.")
                    messagebox.showerror("Launcher", val)
                    self.btn_install.config(state="normal")
        except queue.Empty:
            pass
        self.root.after(100, self.poll)


if __name__ == "__main__":
    root = tk.Tk()
    App(root)
    root.mainloop()
