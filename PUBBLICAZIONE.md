# Come pubblicare il sito Quartz

Questa cartella contiene il progetto **Quartz 4** già configurato in italiano con le tue **27 note di studio** (la pagina iniziale `content/index.md` + tutta la cartella `content/Note/`).  
Tutti i **materiali originali del docente** (`Allegati/`, `.pptx`, `.pdf`, `.docx` e `Modelli/`) sono **esclusi** sia dalla cartella `content/` sia da `quartz.config.ts`.

---

## Opzione consigliata: GitHub Pages (gratuito, senza installare Node.js)

GitHub compila e pubblica automaticamente il sito tramite il workflow già pronto in `.github/workflows/deploy.yml`.

### 1. Crea un repository vuoto su GitHub
1. Vai su https://github.com/new e crea un repository chiamato ad esempio `giudici` (senza README iniziale).
2. Apri `quartz.config.ts` e aggiorna la riga `baseUrl`:
   ```ts
   baseUrl: "TUO-UTENTE.github.io/giudici",
   ```

### 2. Carica il progetto dal Terminale
```bash
cd "/Users/tkalac/My Drive/SBF/Giudici/sito-quartz"
git add .
git commit -m "Prima pubblicazione appunti Libro dei Giudici"
git remote add origin https://github.com/TUO-UTENTE/giudici.git
git push -u origin main
```

### 3. Attiva GitHub Pages
1. Nel repository su GitHub vai su **Settings → Pages**.
2. Alla voce **Build and deployment → Source** seleziona **GitHub Actions**.
3. Dopo circa 1–2 minuti il sito sarà online all’indirizzo `https://TUO-UTENTE.github.io/giudici`.

---

## Alternativa: Cloudflare Pages o Netlify

Dopo aver caricato il repository su GitHub (passo 2):
- Collega il repository su **Cloudflare Pages** o **Netlify**.
- Imposta:
  - **Build command:** `npx quartz build`
  - **Output directory:** `public`
  - **Node version:** `22`

---

## Come aggiornare il sito dopo modifiche in Obsidian

Ogni volta che modifichi o aggiungi note nel vault Obsidian:

```bash
cd "/Users/tkalac/My Drive/SBF/Giudici/sito-quartz"
python3 sync_vault.py
git add content/
git commit -m "Aggiornamento note"
git push
```

Lo script `sync_vault.py` ricopia solo `00 - Indice.md` e `Note/`, esclude sempre i materiali del docente e verifica automaticamente che non ci siano wikilink rotti.
