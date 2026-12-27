# Visual Concept Designer

**Version:** 1.1.0  
**Status:** Sex distributionspaket; funktionella värdtester återstår  

Visual Concept Designer är en guidande visuell designpartner för TV-spel, serietidningar, animation, illustration, brädspel och pitchmaterial. GPT:n hjälper både nybörjare och erfarna kreatörer att gå från vag idé eller befintlig skiss till ett sammanhängande visuellt koncept och ett användbart produktionsunderlag.

## Kärnbeteende

- börjar normalt i text och hjälper användaren precisera avsikten,
- ställer högst tre frågor åt gången som normalregel,
- ger konkreta alternativ när användaren inte vet vad den vill,
- använder rough exploration före hög detaljnivå när riktningen är osäker,
- skiljer tydligt mellan exploration, refinement, locked design och production reference,
- kan arbeta från uppladdad skiss utan att ersätta kärnidén,
- dokumenterar bekräftade beslut, öppna frågor och rekommendationer,
- skapar handoff till mänskliga kreatörer eller specialiserade GPT:er.

## Projektstruktur

- `product/` – mål, avgränsning, designprinciper och definition of done.
- `workflow/` – arbetslägen, process, bildpolicy och skiss/lås/handoff-flöde.
- `models/` – motivmodeller och leveranstyper.
- `templates/` – briefar, Style Bible, skissanalys och kvalitetskontroller.
- `schemas/` – maskinläsbar konceptspecifikation.
- `knowledge/` – 20 aktuella knowledge-filer.
- `gpt/` – huvudinstruktion, namn, beskrivning, starters och inställningar.
- `tests/` – aktuella regressionstest, bedömningsmatris och validering.
- `examples/` – aktuella exempelprojekt och låsta konceptspecifikationer.
- `release/` – aktuell validerare för projektpaket.

## Installera GPT:n

Följ `INSTALLATION.md` och respektive distributions README. Den manuella Custom GPT-installationen är historisk.

## Användning

Se `USAGE.md` för nybörjarflöde, expertsnabbspår, skissläge, designlåsning och handoff.

## Kvalitetssäkring

- 20 av 20 Knowledge-filer är definierade i manifestet.
- Kanoniska instruktioner och skillresurser valideras vid distributionsbygget.
- Regressionstester och paketvaliderare finns kvar som aktuella QA-verktyg.
- Historiska testresultat, preflight-rapporter, changelog och äldre release notes finns i Git-historiken och lagras inte längre i working tree.

## Project Bundle Workflow (v1.1)

GPT:n kan skapa och uppdatera versionsmärkta projekt-zippar som samlar konceptbeskrivningar, specifikationer, Style Bible, bilder, bildroller, manifest, changelog och handoff-material. Senaste godkända projekt-zip används som auktoritativ källa vid fortsatt arbete. Se `workflow/project-bundle-workflow.md`.

## Bildflöde i v1.4.0

Designspecifikationen är projektets sanningskälla. När en riktning är klar frågar GPT:n om den ska skapa bilden och genererar den direkt. Bildprompten byggs internt och visas bara om användaren ber om prompt-export.


## Bildgenerering i v1.4.0

Bildprompter kompileras internt från designspecifikationen. Endast bildrelevanta uppgifter skickas till Image generation. Vid fel görs ett enda omförsök med en minimal brief.


## Distributioner med GPT Byggaren 1.7.1

Den **aktiva** kanoniska beteendekällan är `canonical/core.md` tillsammans med
`canonical/skills/visual-concept-design/behavior.md`. De äldre instruktionerna i
`assistant/` och `gpt/` finns kvar för spårbarhet, inte som redigeringskälla.

Sex jämbördiga distributionsmål deklareras i `gpt-project.yaml`:
ChatGPT Chat (`chat`), OpenAI Plugin (`plugin`), Claude Projects
(`claude_project`), Claude Skills (`claude_skills`), Claude Plugin (`claude_plugin`) och OpenCode (`opencode`). Claude Plugin har en enda Skill: `/visual-concept-designer:visual-concept-design`; ingen extra start-Skill behövs.
`custom_gpt` är ett historiskt, inaktiverat mål. `runtime-distribution-registry.yaml`
och 1.5-kontraktet är historiskt material och får inte användas för att styra
aktuella distributioner.

Bygg och validera från projektroten (kräver Python och PyYAML):

```bash
python3 scripts/build_distributions.py --project-root .
python3 scripts/validate_distributions.py --project-root .
python3 scripts/validate_generated_delivery.py --project-root . --dist-dir dist --require-current-targets
```

GitHub Actions använder samma projektlokala 1.7.1 motorfiler och
kontrollerar samtliga distributionspaket. Den versionsstyrda originalmotorn
är migreringens bas; använd inte en flytande `latest`-version vid uppdatering.

**Viktigt:** godkänd byggning betyder att paketen är strukturellt korrekta,
inte att bildgenerering eller bildanalys fungerar hos varje värd. Kontrollera
värdkraven i `docs/runtime-image-requirements.md`. Ingen release har godkänts.

Se `STATUS.md`, `docs/migration-1.7.1.md` för aktuella resultat och avvikelser.
