# Lab mit pandas, Polars und DuckDB in Docker Compose: eine Frage an Daten auf drei Arten gestellt

[English](README.md) | [Français](README.fr.md) | [Español](README.es.md) | [日本語](README.ja.md) | [Deutsch](README.de.md)

[![check](https://github.com/mitsurutech/lab-dataframes-lab/actions/workflows/check.yml/badge.svg)](https://github.com/mitsurutech/lab-dataframes-lab/actions/workflows/check.yml)

Ein fertiges **Datenanalyse-Lab** für den Unterricht, von der [MitsuruTech-Lernplattform](https://mitsurutech.co.uk/de/learning), auf der Schulen, Colleges und Hochschulen jedem Lernenden eigene Datenbanken, Container und ein Terminal im Browser geben. Jeder Lernende bekommt ein Python mit drei Datenwerkzeugen nebeneinander, **pandas**, **Polars** und **DuckDB**, eine Datendatei, ein Trimester erfundener Verkäufe an den drei Theken einer Schulcafeteria, und kurze Skripte, die ihr mit jedem Werkzeug dieselbe Frage stellen: Wie viel hat jede Theke eingenommen? Ein letztes Skript fragt alle drei und prüft, dass ihre Antworten übereinstimmen.

Es ist eine einzige `docker-compose`-Datei, `compose.yaml`, und sie läuft auf dem eigenen Rechner genauso wie auf der Plattform, wo jeder Lernende eine private Kopie ohne Weg ins Internet bekommt. Außer dem einen festgelegten Image wird nichts heruntergeladen.

## Was drin ist

Ein Dienst, `data`, auf [`ghcr.io/mitsurutech/dataframes-python`](https://github.com/mitsurutech/dataframes-python-image), einem eigenen Image, öffentlich gebaut aus dem offiziellen Python-3.12-Image mit pandas, Polars, DuckDB und PyArrow, aus PyPI mit geprüften Hashes installiert. Er läuft unter einem Konto ohne Privilegien mit 512 MB Speicher. Der Entrypoint schreibt jede Datei aus festem Text in seinen Arbeitsordner; `src/` enthält dieselben Dateien zum Lesen, und `test/check.sh` prüft, dass sie übereinstimmen.

- `sales.csv`, beim Start des Labs von `make_data.py` aus einem festen Seed erzeugt, sodass jede Kopie dieselben 6.000 Zeilen enthält (day, counter, item, qty und pence). Geld wird in ganzen Pence geführt, also ist eine Summe in jedem Werkzeug exakt.
- `look.py`, ein erster Blick auf die Datei mit pandas.
- `ask_pandas.py`, `ask_polars.py` und `ask_duckdb.py`, dieselbe Frage mit jedem Werkzeug: die Pence, die jede Theke eingenommen hat.
- `compare.py`, das alle drei fragt, die Antworten sortiert und prüft, dass sie übereinstimmen.
- `make_data.py`, das die Datei erzeugt hat und auf Wunsch eine größere erzeugt.
- `week.csv`, eine Woche aus einer neuen Kasse mit Lücken und einem in Pfund eingetippten Preis, und vier Skripte, die sie lesen: `show_types.py` (welchen Typ jedes Werkzeug jeder Spalte gibt), `dates.py`, `naive_sum.py` und `clean_sum.py`, für die Lektion des Moduls über Typen und fehlende Werte.

## Was es zeigt

```bash
docker exec data python3 look.py
```

pandas liest die Datei in einen DataFrame mit 6.000 Zeilen und 5 Spalten.

```bash
docker exec data python3 compare.py
```

Nach Theke gruppiert und die Pence summiert ergibt sich in allen drei Werkzeugen Main hall 665060, Sports hall 399670 und Library 262910, und die letzte Zeile ist `all three agree`. Die Werkzeuge listen die Theken in unterschiedlicher Reihenfolge, und die von DuckDB kann sich von Lauf zu Lauf ändern, deshalb vergleicht die Prüfung sortierte Paare und nie die Reihenfolge, in der die Zeilen kamen. `docker exec data python3 make_data.py 200000 big.csv` erzeugt eine größere Datei derselben Art.

## Auf der Plattform

Die Plattform gibt jedem Lernenden eine eigene Kopie eines Labs im Browser, mit einem Terminal daneben. Das Terminal hat kein Python und erreicht deshalb das des Labs mit `docker exec data`.

**Zum Ausprobieren:** Öffnen Sie die [Container-Seite](https://mitsurutech.co.uk/container), suchen Sie dieses Lab unter **Sample labs** und drücken Sie Start. Ein kostenloses Konto ist nötig.

**Als Aufgabe für eine Klasse:**

1. Legen Sie in Ihrem Modul eine Aufgabe vom Typ **Lab** an und wählen Sie **In a GitHub repository**.
2. Geben Sie `https://github.com/mitsurutech/lab-dataframes-lab` mit dem Branch `main` an. Die Compose-Datei ist die voreingestellte, `compose.yaml`. Forken Sie das Repository zuerst, wenn Sie es ändern möchten, etwa um ein Skript mit einer eigenen Frage hinzuzufügen.
3. Veröffentlichen Sie. Die Kopie jedes Lernenden startet von dem Commit, den Sie veröffentlicht haben, eine spätere Änderung hier verändert also kein bereits gestelltes Lab.

**Was Sie verlangen können:** eine eigene Frage (zum Beispiel, welcher Artikel in der Library am meisten eingebracht hat), mit allen drei Werkzeugen gestellt, die drei Antworten und einen Satz dazu, wie geprüft wurde, dass die Antworten übereinstimmen. Nichts wird automatisch bewertet.

Die [Handbuchseite zum Dataframes-Lab](https://mitsurutech.co.uk/de/help/lab-dataframes-lab) und der [Leitfaden zu Container-Labs](https://mitsurutech.co.uk/de/help/labs) decken den Rest ab. Die passende Grundlagenlektion ist [DataFrame Basics](https://mitsurutech.co.uk/de/resources/basics/dataframe-basics). Noch kein Konto für Ihre Einrichtung? [Das erste Jahr ist kostenlos](https://mitsurutech.co.uk/de/pricing) für bis zu 50 Lernende, und [die Anmeldung](https://mitsurutech.co.uk/signup) braucht nur eine E-Mail-Adresse.

## Auf dem eigenen Rechner

Sie brauchen Docker mit dem Compose-Plugin.

```bash
docker compose up -d
docker compose exec data python3 compare.py
```

Entfernen Sie es mit `docker compose down`.

## Was in einem Lab nicht geht

Das Lab hat keinen Weg ins Internet, also lässt sich darin nichts installieren oder herunterladen. **Nichts wird gespeichert**: Wer das Lab stoppt, verliert jede Datei, deshalb kopieren Lernende ihre Arbeit vorher heraus. Der Kommentar oben in `compose.yaml` sagt, was das Lab ist und was abzugeben ist.

## Das Lab prüfen

`test/check.sh` startet das Lab so, wie der Runner der Plattform jeden Dienst startet (alle Capabilities entfernt, `no-new-privileges`, eine Prozessgrenze, eine Speichergrenze und kein Weg ins Internet), und prüft dann, was diese Seite verspricht: die Dateien, die ersten Zeilen, den ersten Blick von pandas exakt, die Summen der drei Werkzeuge (die Zeilen von Polars und DuckDB als Menge, da sich ihre Reihenfolge ändert), `all three agree` und die größere Datei. Es braucht Docker und läuft bei jedem Push, das ist das Abzeichen oben.

```bash
test/check.sh
```

## Lizenz

Dieses Werk steht unter der Lizenz [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.de). Sie dürfen es zum Lernen und Lehren teilen und bearbeiten, wenn Sie Mitsuru Technologies Ltd nennen, es nicht kommerziell nutzen und alles, was Sie daraus machen, unter derselben Lizenz weitergeben. Der vollständige Text steht in der Datei `LICENSE`.

Die Werkzeuge im Image behalten die Lizenzen ihrer eigenen Projekte: pandas BSD-3-Clause, Polars und DuckDB MIT, PyArrow Apache-2.0. Das [Repository des Images](https://github.com/mitsurutech/dataframes-python-image) listet jedes enthaltene Paket.

## Über

Erstellt von [Mitsuru Technologies](https://mitsurutech.co.uk/de) für die [MitsuruTech-Lernplattform](https://mitsurutech.co.uk/de/learning): Python, Java, Go, Node, SQL und Linux im Browser für Schulen und Colleges, mit Container-Labs, aus GitHub bereitgestellten Web-Apps und Quizzen, die sich selbst bewerten. Probieren Sie Code ohne Konto im [Playground](https://mitsurutech.co.uk/playground) aus.

Weitere Labs vom selben Ort: [lab-jupyter-data](https://github.com/mitsurutech/lab-jupyter-data), [lab-spark](https://github.com/mitsurutech/lab-spark), [lab-kafka](https://github.com/mitsurutech/lab-kafka), [lab-sysdesign-lab](https://github.com/mitsurutech/lab-sysdesign-lab).
