# cloud_arbeit: Arbeitsdateien der Cloud-Sitzungen

Cloud-Container sind flüchtig: alles unter `/tmp/claude-0/` ist nach dem Ende einer Sitzung weg. Damit nichts verloren
geht, liegt hier eine Kopie aller Text-Arbeitsdateien (Skripte, Prompts, Job- und Medien-IDs, Prüfberichte, Notizen),
in derselben Ordnerstruktur wie unter `/tmp/claude-0/`.

## Sichern (laufend, nach jedem Arbeitsschritt)
```bash
bash immoviz/cloud_arbeit/sichern.sh
git add immoviz/cloud_arbeit && git commit -m "cloud_arbeit: Sicherung" && git push origin HEAD:claude/elegant-euler-opd1o5
```

## Wiederherstellen in einer neuen Sitzung
```bash
mkdir -p /tmp/claude-0 && cp -r immoviz/cloud_arbeit/* /tmp/claude-0/
```
Die Skripte erwarten das Repo unter `/home/user/unio-immoviz` und die Arbeitsordner unter `/tmp/claude-0/`.

## Was hier nicht liegt (absichtlich)
- Schlüssel und Tokens (z. B. Google Maps): nur als Umgebungsvariable bzw. in den Umgebungseinstellungen.
- Signierte Upload-Links (`*urls.txt`, `up.txt`), Kundenpläne (`noma_plan/`), Kundenvisualisierungen (Interior-Vorlagen),
  Drive-Links: öffentliches Repo. Was davon lokal liegt, steht in `immoviz/UEBERGABE.md`.
- Bilder (KI-Rohbilder, Kontaktbögen, ZIPs): die Endbilder liegen unter `projects/*/renders/higgsfield/`; KI-Rohbilder
  lassen sich über die Job-IDs (in den `jobs*`- und `LIESMICH`-Dateien) von Higgsfield erneut laden.

## Wichtigste Dateien
- `skripte/`: Nachbearbeitung (`r12_nach.sh`, `r11e_nach.sh`, ...), Prompt-Generatoren (`r12_kurz.py`, `r12_prompts.py`),
  Laden (`r12_laden.sh`), Wache auf neue Mac-Commits (`wache.sh`).
- `noma_r12/LIESMICH.txt`: Ablauf und Stand Runde 12h; `noma_r11/hf/`: Prompts und Jobs Runde 11.
