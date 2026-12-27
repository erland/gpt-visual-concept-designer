# Migration 1.7.1 – projekt 1.1.0, 2026-12-27

Bas: main, commit c73f3fb0aa53902d931e88764dc41b84f91c6aa7 (201 källfiler).
Kanonisk instruktion och alla 24 explicita Skill-referenser bevaras. En enda
Skill innebär att en extra start-Skill inte tillför routing. Projekt-ID var
redan visual-concept-designer och behålls för alla distributioner.

Originalmotorns självtest: PASS (källa, materialisering, SHA-256, installation,
smokebygge med sex runtimearkiv). Den generella kopieringsmigreringen avbröts
säkert då ett befintligt rekonstruerat dokument annars hade skrivits över.
En ny oförändrad kopia migrerades med motorns egna upgrade_runtime_targets
och install_distribution_engine med --require-current-targets.

Claude Plugin tillkom enligt kontrakt 2. Ingen separat projekt-Engine: inga
deklarerade lokala runtimeverktyg; kod- och bildfunktioner tillhandahålls av värden.
Äldre 1.5-kontrakt, analysrapporter, validatorer och identiska historiska
instruktioner är spårbarhet, inte byggkällor. De behålls avsiktligt. Aktuella
motorfiler har ersatts via originalinstalleraren, lint och verifiering av
leveransfiler har kopierats oförändrade från samma motor till CI.

Kontroller: kanonisk lint (0 fel, historisk dupliceringsvarning), 30 testfall
inventerade, 10 statiska bildkontraktskontroller, leveranskontrakt, distribuerade
arkiv och SHA-256. Detta är inte 30 körda språkmodelltestfall. Ingen
funktionell värdverifiering har utförts. Claude Plugin har samma bildberoenden
som Claude Skills. GitHub Actions behöver köras på PR; release_ready är false.

Hygienkontroll: inga blockerare. HY200 för T25-specification-over-old-prompt.md
är en namnheuristik, inte en överflödig kopia: T25 är ett aktuellt testfall och
behålls. GP210 är historiska instruktionskopior som bevaras byteidentiska.
