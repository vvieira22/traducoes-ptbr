#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Valida catalog.json, manifestos e arquivos locais do hub."""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
errors = []
warnings = []
sha_re = re.compile(r"^[A-Fa-f0-9]{64}$")
id_re = re.compile(r"^[a-z0-9-]+$")
url_re = re.compile(r"^https://")


def err(msg):
    errors.append(msg)


def warn(msg):
    warnings.append(msg)


def load_json(path):
    try:
        return json.load(open(path, encoding="utf-8"))
    except Exception as e:
        err("JSON inválido em %s: %s" % (path, e))
        return None


def check_artifact(label, art):
    if not isinstance(art, dict):
        err("%s ausente ou inválido" % label)
        return
    for k in ("url", "sha256", "size"):
        if k not in art:
            err("%s sem %s" % (label, k))
    if art.get("url") and not url_re.match(art["url"]):
        err("%s.url não é HTTPS: %s" % (label, art["url"]))
    if art.get("sha256") and not sha_re.match(str(art["sha256"])):
        err("%s.sha256 inválido" % label)
    if "size" in art and (not isinstance(art["size"], int) or art["size"] <= 0):
        err("%s.size inválido" % label)


def main():
    cat_path = os.path.join(ROOT, "catalog.json")
    if not os.path.isfile(cat_path):
        print("catalog.json não encontrado")
        return 1
    cat = load_json(cat_path)
    if cat is None:
        return 1

    for k in ("version", "updated_at", "games"):
        if k not in cat:
            err("catalog.json sem %s" % k)
    games = cat.get("games", [])
    if not isinstance(games, list) or not games:
        err("catalog.json sem games")

    seen_ids = set()
    seen_appids = set()

    for g in games:
        gid = g.get("id", "?")
        for k in ("id", "name", "steam_appid", "build", "language", "version", "status", "installer", "source", "credits"):
            if k not in g:
                err("%s sem %s" % (gid, k))
        if g.get("id") and not id_re.match(g["id"]):
            err("%s: id inválido" % gid)
        if gid in seen_ids:
            err("%s: id duplicado" % gid)
        seen_ids.add(gid)
        appid = g.get("steam_appid")
        if not isinstance(appid, int) or appid <= 0:
            err("%s: steam_appid inválido" % gid)
        elif appid in seen_appids:
            err("%s: steam_appid duplicado" % gid)
        else:
            seen_appids.add(appid)

        check_artifact("%s.installer" % gid, g.get("installer"))
        if "package" in g:
            check_artifact("%s.package" % gid, g["package"])
        check_artifact("%s.source" % gid, g["source"])

        man_rel = g.get("manifest")
        if not man_rel:
            err("%s sem manifest" % gid)
        else:
            man_path = os.path.join(ROOT, man_rel)
            if not os.path.isfile(man_path):
                err("%s: manifest não existe: %s" % (gid, man_rel))
            else:
                man = load_json(man_path)
                if man:
                    if man.get("id") != gid:
                        err("%s: manifest.id diferente (%s)" % (gid, man.get("id")))
                    for k in ("installer", "source"):
                        if k in man and k in g:
                            if man[k].get("sha256", "").upper() != g[k].get("sha256", "").upper():
                                err("%s: hash de %s diverge entre catálogo e manifesto" % (gid, k))
                            if man[k].get("size") != g[k].get("size"):
                                err("%s: tamanho de %s diverge entre catálogo e manifesto" % (gid, k))

        for shot in g.get("screenshots", []):
            if not os.path.isfile(os.path.join(ROOT, shot)):
                err("%s: screenshot não existe: %s" % (gid, shot))

    for w in warnings:
        print("AVISO:", w)
    if errors:
        for e in errors:
            print("ERRO:", e)
        print("\n%d erro(s)." % len(errors))
        return 1
    print("OK: catálogo válido (%d jogo(s))." % len(games))
    return 0


if __name__ == "__main__":
    sys.exit(main())
