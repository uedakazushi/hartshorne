# Hartshorne 分解予想と局所自由性の障害

2026-12-13 / v2.2

**再開時は [現行研究方針](00_research_plan.md) を最初に読む。** 正本は本repoのmain、全体の入口は [research-hub](https://github.com/uedakazushi/research-hub)。

標数0のP^n、n≥7の階数2束の分解予想を最上位目標とする。**Tiplerの指定flagに沿う明示的代表層について、全パラメータ・全次元で平滑化不能を証明した。** 同じChern多項式を持つ全ての層を排除したわけではなく、新しい次元範囲・Chern類範囲の分解は未達成。次の主線は、局所的に平滑化可能な商写像と高余次元のChern補正の両立である。

**P4上でHorrocks–Mumford束と同じChern類(−1,4,0,0)を持つ安定トーリックtorsion-free層を構成し、任意のDVR変形に対する非平滑化を証明した。** この点はbundle locusの閉包の外にあり、固定Hilbert多項式の全Giesekerモジュライは可約である。証明は独立点検済み、具体的結論の新規性は未確認。成分の次元・連結性・完全分類は未決定である。

## 得られていること

| 内容 | 状態・限界 |
| --- | --- |
| 最終syzygyによる平滑化障害 | 三次元局所模型の解消のBetti数(4,3,1)と最終列(x,−z^p,y)から、四次元の全空間上のExt欠陥が残存すると証明。任意のDVR変形、非同変変形、分岐を含む。完全証明・独立点検済み。Chenの既知の最小例と同じ機構。 |
| Tipler構成への適用 | Proposition6.2の指定flag、最初の幅(1,b,c)、p3≥1の代表層は平滑化不能。残りの幅と指定高余次元修正は任意。Theorems1.7–1.9の明示的代表元を含む。具体的一括適用の独立新規性は未確定。 |
| 局所自己Ext | 全b,c,p≥1で長さExt1(E,E)=3bc+3p+min(c,p)、長さExt2(E,E)=4p。全指標・完全列を証明。指標0はないが非同変一次変形は存在。19例の全指標で厳密検算。 |
| 平方因子型の斉次変形 | Chenの既知の局所行列を斉次化し平坦族を構成。n=3では束、n≥4・δ=b+1−a>0では余次元4完全交叉Dに特異性を持つ反射層。Ext1=O_D(−a)、Ext2=O_D(δ)、Fitt2=I_D³。変形後の反射層も高さ障害により非平滑化。完全証明・独立点検済み。 |
| 大域Chern類と公式の限界 | 平方因子型はc3=0、c4=−5abδ。b=2aの安定系列では高余次元補正が必要。係数−5は模型固有であり、安定反射層/P4でc4=−21・両局所Ext長4となる反例も証明した。 |
| Chern補正後の非平滑化 | 完全交叉商T=R/(x,y^s,z^q,w^r)のTor2比較を決定。階数1なら最終列の4成分が高さ障害を与える。長さ20のHM Chern同値例と長さ60の高次元例を構成・排除。階数0の商は未判定。 |
| 一方向接続とAtiyah縮約 | 非分解E/Pn、n≥2ならH0(T(-1))→Ext1(E,E(-1))が単射。二つの一次分裂中心があれば分解。Luk–Yauの既知原理の自己完結な代数的証明を保持。 |
| 有限厚化と法線係数 | Jordan欠損、regularity上界、端階数1の交代形式モナドの分裂次数、座標冪引戻しの全超平面・中心分類。高次元rank2で分裂を強制する入力は未解決。 |
| 全負捩りの不可視延長 | 安定rank2 E/P2、c1=0,c2=4,H1(E(1))=0でG1は12次元、G2は4次元、G≥3は零。二重Yoneda積は零、G1とG2はSerre直交補。完全証明・独立点検済み、具体的新規性未確認。 |
| 形式延長と大域的反射層 | 全一次ghostが形式厚化へ延長する。同じ二項解消のP3への持上げはc3=12、階数低下スキーム長12の反射層。他の局所自由延長の不存在は主張しない。 |
| 補助判定・再現資産 | 非分解束へ平滑化するFはdim Ext1(F,F(−1))≥n+1。Schwarzenberger条件、Jordan欠損、局所Ext・自己Extの厳密計算を保持。数値的許容を束の存在としない。 |

局所syzygyの障害、接続による分解、既存の束の構成、ghost lemma、トーリック還元は既知の入力と区別する。主原稿は独立新規性・公表価値を確認中の研究草稿であり、投稿・公表版の更新を意味しない。

## 次の課題

長さ20・60の具体的な補正商を排除したので、次はTor2比較が零となるg0、g1からの商、またはcurvilinear商を調べる。まずa=2,b=4のHM Chern同値な候補について、最終列の第五成分を変形する際の中間微分との整合性を解く。高さ障害が出ないことを平滑化可能性と混同しない。P4の可約性の先行研究照合も継続し、高次元では第五以上のChern補正を管理する。非安定束とP7の孤立cohomology境界は並行課題として保持する。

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
| [notes/fourfold_reflexive_counterexample.md](notes/fourfold_reflexive_counterexample.md) | 一般の反射層ではExt欠陥長からc4を決められない反例 |
| [notes/codimension_four_modifications.md](notes/codimension_four_modifications.md) | Tor比較による商の分類、残る候補、三次元の局所Chern法の限界 |
| [notes/literature.md](notes/literature.md) | 一次資料・定理番号・適用範囲・新規性の確認 |
| [notes/arithmetic_obstructions.md](notes/arithmetic_obstructions.md) | 数値条件の証明と既知結果との比較 |
| [computations/](computations/) | 厳密計算と再現手順 |

## 再現・組版

```sh
python computations/schwarzenberger.py --verify
python computations/jet_defects.py --verify
python computations/local_ext_models.py --verify
python computations/local_self_ext.py --verify
python computations/square_modifications.py --verify
latexmk
```

計算はPython3.10以上の標準ライブラリ。組版にはLuaLaTeX、LuaTeX-ja、latexmk、BibTeX、日本語フォントが必要。repo全体をVS Codeで開きLaTeX Workshopの既定レシピを使う。PDFとSyncTeXはbuild/、Gitでは追跡しない。分割原稿のroot指定は主原稿に合わせてある。

## 検証状態

- 最終syzygyの高さ障害、Tiplerの局所模型との同定、指定代表層の非平滑化を独立に論理点検した。一般ファイバーの局所化と再完備化の違いも原稿に明記。局所自己Extは一般の代数的証明と別の行列計算で検証した。形式証明器による確認ではない。
- 大域単項式模型のK0表示、平方因子型の斉次平坦族、Ext層・Fittingイデアル、Chern類を独立に導出・点検した。一般反射層への係数−5の拡張は反例で排除した。これらは形式証明器による検証ではない。
- Chen2026のTheorem2.3、Proposition3.1・3.5、Example3.7、Lemma3.10、Perrinの2001年原稿の必要条件、Tipler v3の指定箇所を一次資料で確認。Tiplerの刊行書誌情報を確認したが、定理番号はv3に固定した。局所機構と具体的適用の新規性を区別する。
- 今回の局所自己Extは19例・3136指標・6272回の有理数体上の厳密な階数評価で全指標が一致した。検査箱が全ての非零指標を含むことも証明している。
- 同日既確認の算術は1687組のChern数、次数48まで・15素数。Jordan欠損は40組・456階数。局所双対Extは5例・133次数成分・266階数。今回これらの変更していない計算は再実行していない。
- 平方因子型の行列について、整数係数多項式環上のMu=0、全4次小行列式零、三次単項式20個の小行列式証明書を検算。別に81組で斉次次数・c1〜c5・分解境界を厳密検算した。
- Tor2判定、HM Chern同値例の商写像・最小Betti数・安定性・Chern類、Quot上の曲線によるモジュライ可約性の証明を独立点検した。HM原典§2・§4、Simpson Theorem1.21・Lemma1.24の一次本文を確認。全torsion-freeモジュライのこの可約性の独立新規性は未確認。
- 主原稿v0.6はLuaLaTeX・BibTeX・latexmkにより36ページのPDFとSyncTeXを生成。最終ログに未定義参照・引用、Overfull/Underfull警告はない。全ページの縮小一覧と、斉次行列・Tor判定・HM例・moduli可約性を含む主要ページの表示を点検した。標準TeXのformat・日本語依存が不足する実行環境では利用可能な補助TeX環境を指定した。完全なTeX Live環境では上記latexmkを用いる。
- VS CodeのUI操作と形式証明器は未実行。代表層の平滑化不能は証明したが、全トーリック候補の分類・全候補の大域Ext・Hartshorne予想全体の解決は未達成。
