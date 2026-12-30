# pandas, Polars and DuckDB lab with Docker Compose: one data question asked three ways

[English](README.md) | [Français](README.fr.md) | [Español](README.es.md) | [日本語](README.ja.md) | [Deutsch](README.de.md)

[![check](https://github.com/mitsurutech/lab-dataframes-lab/actions/workflows/check.yml/badge.svg)](https://github.com/mitsurutech/lab-dataframes-lab/actions/workflows/check.yml)

A ready-made **data analysis lab** for classrooms, from the [MitsuruTech Learning Platform](https://mitsurutech.co.uk/learning), where schools, colleges and universities give every student their own databases, containers and terminal in the browser. Each student gets a Python with three data tools side by side, **pandas**, **Polars** and **DuckDB**, one data file, a term of made-up sales at a college cafe's three counters, and short scripts that ask the same question of it with each tool: how much did each counter take? A last script asks all three and checks that their answers agree.

It is one `docker-compose` file, `compose.yaml`, and it runs the same on your own machine as it does on the platform, where every student gets a private copy with no way out to the internet. Nothing is downloaded beyond the one pinned image.

## What is in it

One service, `data`, on [`ghcr.io/mitsurutech/dataframes-python`](https://github.com/mitsurutech/dataframes-python-image), an image of ours built in the open from the official Python 3.12 image with pandas, Polars, DuckDB and PyArrow installed from PyPI with checked hashes. It runs as an unprivileged account with 512 MB of memory. The entrypoint writes every file into its working folder from fixed text; `src/` holds the same files to read, and `test/check.sh` checks they match.

- `sales.csv`, made when the lab starts by `make_data.py` from a fixed seed, so every copy holds the same 6,000 rows (day, counter, item, qty and pence). Money is kept in whole pence, so a total is exact in every tool.
- `look.py`, a first look at the file with pandas.
- `ask_pandas.py`, `ask_polars.py` and `ask_duckdb.py`, the same question with each tool: the pence each counter took.
- `compare.py`, which asks all three, sorts the answers and checks that they agree.
- `make_data.py`, which made the file and makes a bigger one when asked.
- `week.csv`, a week from a new till with gaps in it and one price typed in pounds, and four scripts that read it: `show_types.py` (the type each tool gives each column), `dates.py`, `naive_sum.py` and `clean_sum.py`, for the module's lesson on types and missing values.

## What it shows

```bash
docker exec data python3 look.py
```

pandas reads the file into a DataFrame of 6,000 rows and 5 columns.

```bash
docker exec data python3 compare.py
```

Grouping by counter and totalling the pence gives Main hall 665060, Sports hall 399670 and Library 262910 in all three tools, and the last line is `all three agree`. The tools list the counters in different orders, and DuckDB's order can change from one run to the next, so the check compares sorted pairs and never the order the lines came out in. `docker exec data python3 make_data.py 200000 big.csv` makes a bigger file of the same kind.

## Using it on the platform

The platform gives every student their own copy of a lab, in the browser, with a terminal beside it. The terminal has no Python, so it reaches the lab's with `docker exec data`.

**To try it:** open the [container page](https://mitsurutech.co.uk/container), find this lab in **Sample labs** and press Start. It needs a free account.

**To set it as work for a class:**

1. In your module, make a task of type **Lab** and choose **In a GitHub repository**.
2. Give `https://github.com/mitsurutech/lab-dataframes-lab` with the branch `main`. The compose file is the default, `compose.yaml`. Fork the repository first if you want to change it, for example to add a script that asks a question of your own.
3. Publish. Every student's copy starts from the commit you published, so a later change here does not alter a lab already set.

**What to ask for:** one question of their own (for example which item earned most at the Library) asked with all three tools, the three answers, and a sentence on how they checked that the answers agree. Nothing is marked automatically.

The help manual's [page for the dataframes lab](https://mitsurutech.co.uk/help/lab-dataframes-lab) and its [guide to container labs](https://mitsurutech.co.uk/help/labs) cover the rest. The matching basic lesson is [DataFrame Basics](https://mitsurutech.co.uk/resources/basics/dataframe-basics). No college account yet? [Your first year is free](https://mitsurutech.co.uk/pricing) for up to 50 students, and [signing up](https://mitsurutech.co.uk/signup) takes an email address.

## Running it on your own machine

You need Docker with the Compose plugin.

```bash
docker compose up -d
docker compose exec data python3 compare.py
```

Remove it with `docker compose down`.

## What does not work in a lab

The lab has no way out to the internet, so nothing can be installed or downloaded into it. **Nothing is saved**: stopping the lab forgets every file, so a student copies their work out before they stop it. The comment at the top of `compose.yaml` says what the lab is and what to hand in.

## Checking the lab

`test/check.sh` starts the lab the way the platform's runner starts every service (all capabilities dropped, `no-new-privileges`, a process limit, a memory limit, and no way out to the internet) and then checks what this page promises: the files, the first rows, pandas' first look exactly, the three tools' totals (the lines Polars and DuckDB print as a set, since their order changes), `all three agree`, and the bigger file. It needs Docker and runs on every push, which is the badge at the top.

```bash
test/check.sh
```

## Licence

This work is licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). You may share it and adapt it for learning and teaching, if you credit Mitsuru Technologies Ltd, do not use it commercially, and share anything you make from it under the same licence. The full text is in the `LICENSE` file.

The tools in the image keep their own projects' licences: pandas BSD-3-Clause, Polars and DuckDB MIT, PyArrow Apache-2.0. The [image's repository](https://github.com/mitsurutech/dataframes-python-image) lists every package in it.

## About

Made by [Mitsuru Technologies](https://mitsurutech.co.uk) for the [MitsuruTech Learning Platform](https://mitsurutech.co.uk/learning): Python, Java, Go, Node, SQL and Linux in the browser for schools and colleges, with container labs, web apps deployed from GitHub, and quizzes that mark themselves. Try code with no account in the [playground](https://mitsurutech.co.uk/playground).

More labs from the same place: [lab-jupyter-data](https://github.com/mitsurutech/lab-jupyter-data), [lab-spark](https://github.com/mitsurutech/lab-spark), [lab-kafka](https://github.com/mitsurutech/lab-kafka), [lab-sysdesign-lab](https://github.com/mitsurutech/lab-sysdesign-lab).
