# Hartshorne 分解予想と局所自由性の障害

2026-12-13 / v2.1

**再開時は [現行研究方針](00_research_plan.md) を最初に読む。** 正本は本repoのmain、全体の入口は [research-hub](https://github.com/uedakazushi/research-hub)。

標数0のP^n、n≥7の階数2束の分解予想を最上位目標とする。**Tiplerの指定flagに沿う明示的代表層について、全パラメータ・全次元で平滑化不能を証明した。** 同じChern多項式を持つ全ての層を排除したわけではなく、新しい次元範囲・Chern類範囲の分解は未達成。次の主線は、局所的に平滑化可能な商写像と高余次元のChern補正の両立である。

## 得られていること

| 内容 | 状態・限界 |
| --- | --- |
| 最終syzygyによる平滑化障害 | 三次元局所模型の解消のBetti数(4,3,1)と最終列(x,−z^p,y)から、四次元の全空間上のExt欠陥が残存すると証明。任意のDVR変形、非同変変形、分岐を含む。完全証明・独立点検済み。Chenの既知の最小例と同じ機構。 |
| Tipler構成への適用 | Proposition6.2の指定flag、最初の幅(1,b,c)、p3≥1の代表層は平滑化不能。残りの幅と指定高余次元修正は任意。Theorems1.7–1.9の明示的代表元を含む。具体的一括適用の独立新規性は未確定。 |
| 局所自己Ext | 全b,c,p≥1で長さExt1(E,E)=3bc+3p+min(c,p)、長さExt2(E,E)=4p。全指標・完全列を証明。指標0はないが非同変一次変形は存在。19例の全指標で厳密検算。 |
| 大域的表示と次の候補 | 三正幅のflag型を飽和単項式商の核として表示。Chenの局所平滑化可能な平方因子型商の大域化ではc3=0、c4=5ab(a−b−1)。b=2aの安定系列には高余次元補正が必要。実際の補正商と平滑化の両立は未解決。 |
| 一方向接続とAtiyah縮約 | 非分解E/Pn、n≥2ならH0(T(-1))→Ext1(E,E(-1))が単射。二つの一次分裂中心があれば分解。Luk–Yauの既知原理の自己完結な代数的証明を保持。 |
| 有限厚化と法線係数 | Jordan欠損、regularity上界、端階数1の交代形式モナドの分裂次数、座標冪引戻しの全超平面・中心分類。高次元rank2で分裂を強制する入力は未解決。 |
| 全負捩りの不可視延長 | 安定rank2 E/P2、c1=0,c2=4,H1(E(1))=0でG1は12次元、G2は4次元、G≥3は零。二重Yoneda積は零、G1とG2はSerre直交補。完全証明・独立点検済み、具体的新規性未確認。 |
| 形式延長と大域的反射層 | 全一次ghostが形式厚化へ延長する。同じ二項解消のP3への持上げはc3=12、階数低下スキーム長12の反射層。他の局所自由延長の不存在は主張しない。 |
| 補助判定・再現資産 | 非分解束へ平滑化するFはdim Ext1(F,F(−1))≥n+1。Schwarzenberger条件、Jordan欠損、局所Ext・自己Extの厳密計算を保持。数値的許容を束の存在としない。 |

局所syzygyの障害、接続による分解、既存の束の構成、ghost lemma、トーリック還元は既知の入力と区別する。主原稿は独立新規性・公表価値を確認中の研究草稿であり、投稿・公表版の更新を意味しない。

## 次の課題

Chenの平方因子型商を出発点とし、余次元4以上でChern類を消す修正が局所平滑化可能性を保つかを調べる。b=2aの安定系列ではc4=−10a²(a+1)で、余次元4の補正cycle classは(5/3)a²(a+1) H⁴を要する。まずa=3の補正量60で、実際の商と自由解消を調べる。局所的な候補が残る場合に非同変変形の貼り合わせと大域障害へ進む。既に排除したflag型の大域自己Ext計算は優先しない。非安定束とP7の孤立cohomology境界は並行課題として保持する。

## 現行資料

| 資料 | 役割 |
| --- | --- |
| [00_research_plan.md](00_research_plan.md) | 現在の評価、目標、次の課題、一般原則・保存許可 |
| [AGENTS.md](AGENTS.md) | 実行・保存・hub更新の指示 |
| [papers/hartshorne.tex](papers/hartshorne.tex) | 主原稿「射影空間上の局所自由性と延長の障害」 |
| [papers/sections/](papers/sections/) | 非平滑化、Atiyah縮約・中心、全ghost・大域化の証明 |
| [notes/research_notes.md](notes/research_notes.md) | 研究ノートの入口と既存の有効な知識 |
| [notes/toric_smoothability.md](notes/toric_smoothability.md) | トーリック研究の入口、排除範囲、補助的な負のExt判定 |
| [notes/local_self_ext.md](notes/local_self_ext.md) | 局所自己Extの完全列、全指標、長さの証明 |
| [notes/toric_global_models.md](notes/toric_global_models.md) | 飽和単項式商、全K0類、平方因子型の次の候補 |
| [notes/literature.md](notes/literature.md) | 一次資料・定理番号・適用範囲・新規性の確認 |
| [notes/arithmetic_obstructions.md](notes/arithmetic_obstructions.md) | 数値条件の証明と既知結果との比較 |
| [computations/](computations/) | 厳密計算と再現手順 |

## 再現・組版

```sh
python computations/schwarzenberger.py --verify
python computations/jet_defects.py --verify
python computations/local_ext_models.py --verify
python computations/local_self_ext.py --verify
latexmk
```

計算はPython3.10以上の標準ライブラリ。組版にはLuaLaTeX、LuaTeX-ja、latexmk、BibTeX、日本語フォントが必要。repo全体をVS Codeで開きLaTeX Workshopの既定レシピを使う。PDFとSyncTeXはbuild/、Gitでは追跡しない。分割原稿のroot指定は主原稿に合わせてある。

## 検証状態

- 最終syzygyの高さ障害、Tiplerの局所模型との同定、指定代表層の非平滑化を独立に論理点検した。一般ファイバーの局所化と再完備化の違いも原稿に明記。局所自己Extは一般の代数的証明と別の行列計算で検証した。形式証明器による確認ではない。
- 大域単項式模型のK0表示、平方因子型商のChern類を独立に導出・点検した。c4・c5の記号展開も一致した。高余次元補正の実在・局所平滑化可能性・大域平滑化は未証明。
- Chen2026のTheorem2.3、Proposition3.1・3.5、Example3.7、Lemma3.10、Perrinの2001年原稿の必要条件、Tipler v3の指定箇所を一次資料で確認。Tiplerの刊行書誌情報を確認したが、定理番号はv3に固定した。局所機構と具体的適用の新規性を区別する。
- 今回の局所自己Extは19例・3136指標・6272回の有理数体上の厳密な階数評価で全指標が一致した。検査箱が全ての非零指標を含むことも証明している。
- 同日既確認の算術は1687組のChern数、次数48まで・15素数。Jordan欠損は40組・456階数。局所双対Extは5例・133次数成分・266階数。今回これらの変更していない計算は再実行していない。
- 主原稿v0.5はLuaLaTeX・BibTeX・latexmkにより29ページのPDFとSyncTeXを生成。最終ログに未定義参照・引用、Overfull/Underfull警告はない。全ページの概観と新しい主証明のページ4・5・7の拡大表示を確認した。標準TeXのformat・日本語依存が不足する実行環境では利用可能な補助TeX環境を指定した。完全なTeX Live環境では上記latexmkを用いる。
- VS CodeのUI操作と形式証明器は未実行。代表層の平滑化不能は証明したが、全トーリック候補の分類・全候補の大域Ext・Hartshorne予想全体の解決は未達成。
