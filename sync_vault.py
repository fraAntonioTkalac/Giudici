#!/usr/bin/env python3
"""
Sincronizza le note di studio dal vault Obsidian verso `sito-quartz/content/`,
ESCLUDENDO automaticamente tutti i materiali originali del docente
(Allegati/, Modelli/, file .docx, .pdf, .pptx).

Uso:
    python3 sync_vault.py
"""

import os
import re
import shutil

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
VAULT_DIR = os.path.dirname(SCRIPT_DIR)
CONTENT_DIR = os.path.join(SCRIPT_DIR, "content")
EXCLUDED_EXTENSIONS = {".docx", ".pdf", ".pptx", ".ppt", ".doc"}


def transform_index(text: str) -> str:
    """Adatta `00 - Indice.md` per diventare la homepage `content/index.md` di Quartz."""
    # Aggiungi `title:` al frontmatter YAML per una testata pulita in Quartz
    if text.startswith("---\n") and "\ntitle:" not in text.split("---", 2)[1]:
        text = text.replace(
            "---\n",
            "---\ntitle: Libro dei Giudici — Indice Generale\n",
            1,
        )

    # Rimuovi la sezione `## Materiali del corso` (contiene i link ai materiali esclusi del docente)
    text = re.sub(
        r"\n## Materiali del corso\n.*?(?=\n---\n|\n## )",
        "\n",
        text,
        flags=re.DOTALL,
    )

    # Rimuovi la sezione `## Struttura del Vault` (riferimenti locali a Modelli/ e Allegati/)
    text = re.sub(
        r"\n---\n\n## Struttura del Vault\n.*$",
        "\n",
        text,
        flags=re.DOTALL,
    )

    # Pulisci eventuali doppie linee orizzontali consecutive
    text = re.sub(r"\n---\n\s*\n---\n", "\n---\n", text)
    return text.strip() + "\n"


def transform_note(text: str) -> str:
    """Adatta i wikilink verso la homepage Quartz (`index`) e assicura compatibilità."""
    text = text.replace("[[00 - Indice]]", "[[index|Indice Generale]]")
    return text


def sync():
    # Pulisci completamente `content/` prima di ricopiare
    if os.path.exists(CONTENT_DIR):
        shutil.rmtree(CONTENT_DIR)
    os.makedirs(CONTENT_DIR, exist_ok=True)

    # 1. Copia `00 - Indice.md` -> `content/index.md`
    src_index = os.path.join(VAULT_DIR, "00 - Indice.md")
    if not os.path.exists(src_index):
        raise FileNotFoundError(f"File MOC non trovato: {src_index}")
    index_txt = open(src_index, encoding="utf-8").read()
    with open(os.path.join(CONTENT_DIR, "index.md"), "w", encoding="utf-8") as f:
        f.write(transform_index(index_txt))

    # 2. Copia ricorsivamente solo `Note/` (solo file .md, mai allegati del docente)
    src_notes = os.path.join(VAULT_DIR, "Note")
    dst_notes = os.path.join(CONTENT_DIR, "Note")
    copied = 1  # index.md

    for root, dirs, files in os.walk(src_notes):
        dirs[:] = [d for d in sorted(dirs) if not d.startswith(".")]
        rel_dir = os.path.relpath(root, src_notes)
        target_dir = dst_notes if rel_dir == "." else os.path.join(dst_notes, rel_dir)
        os.makedirs(target_dir, exist_ok=True)

        for fn in sorted(files):
            if fn.startswith(".") or fn.startswith("~$"):
                continue
            ext = os.path.splitext(fn)[1].lower()
            if ext in EXCLUDED_EXTENSIONS or ext != ".md":
                continue
            src_path = os.path.join(root, fn)
            dst_path = os.path.join(target_dir, fn)
            txt = open(src_path, encoding="utf-8").read()
            with open(dst_path, "w", encoding="utf-8") as f:
                f.write(transform_note(txt))
            copied += 1

    # 3. Verifica integrità di tutti i wikilink dentro `content/`
    known = set()
    md_paths = []
    for root, _, files in os.walk(CONTENT_DIR):
        for fn in files:
            if fn.endswith(".md"):
                known.add(fn[:-3])
                known.add(fn)
                md_paths.append(os.path.join(root, fn))

    broken = []
    total_links = 0
    for p in md_paths:
        txt = open(p, encoding="utf-8").read()
        for m in re.finditer(r"\[\[([^\]|#]+)(?:#[^\]|]+)?(?:\|[^\]]+)?\]\]", txt):
            target = m.group(1).strip()
            total_links += 1
            if target not in known:
                broken.append((os.path.relpath(p, CONTENT_DIR), target))

    print(f"Sincronizzate {copied} note in {CONTENT_DIR} (materiali del docente esclusi).")
    print(f"Wikilink verificati: {total_links} | Link rotti: {len(broken)}")
    if broken:
        for src, tgt in broken:
            print(f"  [!] Link non risolto in {src}: [[{tgt}]]")
        raise SystemExit(1)


if __name__ == "__main__":
    sync()
