# Docker Compose で動かす pandas、Polars、DuckDB のラボ：1 つのデータの質問を 3 通りに

[English](README.md) | [Français](README.fr.md) | [Español](README.es.md) | [日本語](README.ja.md) | [Deutsch](README.de.md)

[![check](https://github.com/mitsurutech/lab-dataframes-lab/actions/workflows/check.yml/badge.svg)](https://github.com/mitsurutech/lab-dataframes-lab/actions/workflows/check.yml)

授業ですぐ使える**データ分析ラボ**です。[MitsuruTech ラーニングプラットフォーム](https://mitsurutech.co.uk/ja/learning)のもので、学校や大学が生徒一人ひとりにブラウザで自分専用のデータベース、コンテナ、ターミナルを用意できます。生徒は **pandas**、**Polars**、**DuckDB** の 3 つのデータツールを並べて入れた Python と、学校のカフェの 3 つのカウンターでの 1 学期分の架空の売上データのファイル 1 つ、そしてそれぞれのツールで同じ質問（各カウンターの売上はいくらか）をする短いスクリプトを受け取ります。最後のスクリプトは 3 つすべてに質問し、答えが一致することを確かめます。

`docker-compose` ファイル `compose.yaml` 1 つだけでできていて、自分のマシンでもプラットフォームでも同じように動きます。プラットフォームでは生徒ごとに、インターネットに出られない専用のコピーが用意されます。固定した 1 つのイメージ以外は何もダウンロードしません。

## 中身

サービスは `data` の 1 つだけで、[`ghcr.io/mitsurutech/dataframes-python`](https://github.com/mitsurutech/dataframes-python-image) で動きます。公式の Python 3.12 イメージに pandas、Polars、DuckDB、PyArrow を PyPI からハッシュを確かめて入れた、当社が公開の場でビルドしているイメージです。非特権アカウントで、メモリ 512 MB で動きます。エントリポイントが決まったテキストから作業フォルダにすべてのファイルを書き出します。`src/` には読むための同じファイルがあり、`test/check.sh` が一致を確かめます。

- `sales.csv`：ラボの起動時に `make_data.py` が固定のシードから作るので、どのコピーにも同じ 6,000 行（day、counter、item、qty、pence）が入ります。金額は整数のペンスなので、どのツールでも合計は正確です。
- `look.py`：pandas でファイルを最初に眺めます。
- `ask_pandas.py`、`ask_polars.py`、`ask_duckdb.py`：同じ質問をそれぞれのツールで。各カウンターの売上（ペンス）です。
- `compare.py`：3 つすべてに質問し、答えを並べ替えて一致を確かめます。
- `make_data.py`：ファイルを作ったスクリプトで、頼めばもっと大きなファイルも作ります。
- `week.csv`：新しいレジの1週間分で、空欄があり、1つの値段がポンドで入力されています。それを読む4つのスクリプト、`show_types.py`（各ツールが各列にどの型を付けたか）、`dates.py`、`naive_sum.py`、`clean_sum.py` もあります。モジュールの型と欠損値の回で使います。

## 何が見られるか

```bash
docker exec data python3 look.py
```

pandas がファイルを 6,000 行 5 列の DataFrame に読み込みます。

```bash
docker exec data python3 compare.py
```

カウンターごとにまとめてペンスを合計すると、3 つのツールすべてで Main hall 665060、Sports hall 399670、Library 262910 になり、最後の行は `all three agree` です。ツールによってカウンターの並び順が違い、DuckDB の順番は実行のたびに変わることがあるので、確認では並べ替えた組を比べ、行が出てきた順番は比べません。`docker exec data python3 make_data.py 200000 big.csv` で同じ種類のもっと大きなファイルができます。

## プラットフォームで使う

プラットフォームでは、生徒一人ひとりにブラウザでラボのコピーが用意され、横にターミナルがあります。ターミナルには Python がないので、`docker exec data` でラボの Python を使います。

**試すには：** [コンテナのページ](https://mitsurutech.co.uk/container)を開き、**Sample labs** でこのラボを探して Start を押します。無料アカウントが必要です。

**クラスの課題にするには：**

1. モジュールで種類が **Lab** のタスクを作り、**In a GitHub repository** を選びます。
2. `https://github.com/mitsurutech/lab-dataframes-lab` とブランチ `main` を指定します。compose ファイルは既定の `compose.yaml` です。変更したい場合は、たとえば自分の質問をするスクリプトを足したい場合は、先にリポジトリを fork してください。
3. 公開します。どの生徒のコピーも公開したコミットから始まるので、あとでここが変わっても、すでに出したラボは変わりません。

**提出してもらうもの：** 自分で考えた質問 1 つ（たとえば Library でいちばん売上の多かった品目はどれか）を 3 つのツールで求めたもの、3 つの答え、そして答えが一致することをどう確かめたかの一文です。自動採点はありません。

詳しくはマニュアルの [データフレームラボのページ](https://mitsurutech.co.uk/ja/help/lab-dataframes-lab) と [コンテナラボのガイド](https://mitsurutech.co.uk/ja/help/labs) をご覧ください。対応する基本レッスンは [DataFrame Basics](https://mitsurutech.co.uk/ja/resources/basics/dataframe-basics) です。学校のアカウントがまだなら、[最初の1年は生徒50人まで無料](https://mitsurutech.co.uk/ja/pricing)で、[登録](https://mitsurutech.co.uk/signup)にはメールアドレスだけが必要です。

## 自分のパソコンで動かす

Compose プラグイン付きの Docker が必要です。

```bash
docker compose up -d
docker compose exec data python3 compare.py
```

`docker compose down` で削除します。

## ラボでできないこと

ラボはインターネットに出られないので、何もインストールやダウンロードはできません。**何も保存されません**：ラボを止めるとすべてのファイルが消えるので、生徒は止める前に自分の作業をコピーしておきます。`compose.yaml` の先頭のコメントに、ラボの内容と提出物が書いてあります。

## ラボの確認

`test/check.sh` は、プラットフォームのランナーがすべてのサービスを起動するのと同じ方法（すべての capability を削除、`no-new-privileges`、プロセス数の制限、メモリの制限、インターネットへの接続なし）でラボを起動し、このページが約束していることを確かめます。ファイル、最初の数行、pandas の最初の眺めが完全に一致すること、3 つのツールの合計（Polars と DuckDB の行は順番が変わるので集合として）、`all three agree`、そして大きなファイルです。Docker が必要で、push のたびに実行されます。それが先頭のバッジです。

```bash
test/check.sh
```

## ライセンス

この作品は [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.ja) でライセンスされています。Mitsuru Technologies Ltd のクレジットを表示し、商用利用せず、作ったものを同じライセンスで共有する限り、学習や教育のために共有・改変できます。全文は `LICENSE` ファイルにあります。

イメージ内のツールは、それぞれのプロジェクトのライセンスのままです。pandas は BSD-3-Clause、Polars と DuckDB は MIT、PyArrow は Apache-2.0 です。[イメージのリポジトリ](https://github.com/mitsurutech/dataframes-python-image)に、中のすべてのパッケージが載っています。

## このラボについて

[Mitsuru Technologies](https://mitsurutech.co.uk/ja) が [MitsuruTech ラーニングプラットフォーム](https://mitsurutech.co.uk/ja/learning) のために作りました。学校向けに、ブラウザで Python、Java、Go、Node、SQL、Linux を使え、コンテナラボ、GitHub からデプロイする Web アプリ、自動採点のクイズがあります。アカウントなしで [プレイグラウンド](https://mitsurutech.co.uk/playground) でコードを試せます。

同じところのほかのラボ：[lab-jupyter-data](https://github.com/mitsurutech/lab-jupyter-data), [lab-spark](https://github.com/mitsurutech/lab-spark), [lab-kafka](https://github.com/mitsurutech/lab-kafka), [lab-sysdesign-lab](https://github.com/mitsurutech/lab-sysdesign-lab)。
