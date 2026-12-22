# Flood-Resource-Allocation-Simulation
A simulation program for evaluating drainage pump truck allocation in flooded areas. It evaluates all 10 possible allocations of three trucks across three regions, considering flood dynamics, economic losses, and social constraints. It also performs sensitivity analysis of natural drainage capacity.

## 概要（Overview）

浸水地域における排水ポンプ車の資源配分を評価するためのシミュレーションプログラムです。

3地域に3台の排水ポンプ車を配置する全10通りの組み合わせについて、浸水状態の時間変化、経済的損失、社会的制約条件を考慮した評価を行います。

また、自然排水能力の変化に対する感度分析を行います。

## 実行環境（Requirements）

- Python 3
- NumPy

### 動作確認環境（Tested Environment）

| 項目（Item） | バージョン・仕様（Version / Specification） |
|---|---|
| OS | Linux Mint 21.3 (Virginia) |
| Architecture | x86_64 |
| Python | 3.10.12 |
| NumPy | 1.21.5 |

上記の環境で動作確認および計算結果の検証を行っています。
これらは動作確認時のバージョンであり、動作に必要な
最低バージョンを示すものではありません。

NumPyがインストールされていない場合：

`python3 -m pip install numpy`

## 実行方法（Usage）

`python3 simulation.py`

外部データファイルは必要ありません。

## 入力条件（Input）

入力条件は、プログラム冒頭に記載されています。

地域面積、初期浸水深、自然排水能力、外部流入量、資産額、時間当たり間接損失などを変更することで、異なる条件でのシミュレーションが可能です。

## 出力内容（Output）

- 排水ポンプ車の地域別配分
- 地域別浸水継続時間
- 推定被害総額
- 被害軽減額
- 最適度
- 配分グループ
- 感度分析結果

## 再現性（Reproducibility）

初期設定における計算結果：

| 評価項目 | 計算結果 |
|---|---:|
| 最適配分（A, B, C） | (1, 1, 1) |
| ポンプ車なしの被害総額 | 213,207,377円 |
| 最小被害総額 | 195,591,977円 |
| 最大被害軽減額 | 17,615,400円 |

## 注意事項（Limitations）

本プログラムは、資源配分の評価方法を説明するための仮想モデルです。

入力条件には仮定値が含まれており、実測データによるモデルの妥当性検証は行っていません。

実際の災害における被害額や最適配分を推定するものではなく、災害対応、避難判断、設備配置などの実際の意思決定に直接使用することを想定していません。

本プログラムは無保証で提供されます。

## ライセンス（License）

MIT License

詳細はLICENSEファイルをご参照ください。

## 開発者（Author）

ホームページ工房いとう
Masaki Ito

https://ishirts22.wixsite.com/homepageito

Web制作／システム開発／データ分析／統計解析／GIS／業務自動化／研究開発支援
