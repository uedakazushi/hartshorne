# Hartshorne 分解予想と局所自由性の障害

2026-12-13 / v2.0

**再開時は [現行研究方針](00_research_plan.md) を最初に読む。** 正本は本repoのmain、全体の入口は [research-hub](https://github.com/uedakazushi/research-hub)。

標数0のP^n、n≥7の階数2束の分解予想を最上位目標とする。**新しい次元範囲・Chern類範囲の分解は未達成。** 高次元への接続を基準に見直し、半安定なトーリック退化候補の大域的smoothabilityを主線とする。非安定束の問題も未解決として保持する。

## 得られていること

| 内容 | 状態・限界 |
| --- | --- |
| 一方向接続とAtiyah縮約 | 標数0、n≥2、非分解EならH0(T(-1))→Ext1(E,E(-1))が単射。二つの射影中心で一次還元が分裂すれば元の束は分解。Luk–Yauの既知原理から自己完結な代数的証明を与え、独立点検した。新しい一般分解定理とはしない。 |
| 有限厚化と法線係数 | Jordan欠損公式、regularity上界、端階数1の交代形式付きモナドの分裂次数、座標冪引戻しの全超平面・中心分類を保持。高次元rank2で分裂を強制する入力は未解決。 |
| 全負捩りの不可視延長 | 安定rank2 E/P2、c1=0,c2=4,H1(E(1))=0では、全cohomologyで検出できないG^a⊂Ext1(E,E(-a))の次元はa=1で12、a=2で4、a≥3で0。二重Yoneda積は全て零で、G^1とG^2はSerre直交補。完全証明・独立点検、具体的結果の新規性は未確認。 |
| 形式延長と大域的反射層 | 全一次ghostが形式厚化へ延長する。同じ二項解消をP3へ持ち上げるとc3=12の反射層になり、階数低下スキームの長さは12。これはその構成の障害であり、他の局所自由延長を排除しない。 |
| トーリック局所模型 | 余次元3模型の自由解消とExt1(E,R)、Ext2(E,R)を証明。Tipler Proposition6.2の指定一族と余次元3軌道の開集合上で同定した。全チャートの貼り合わせ、Ext(E,E)、平滑化不能への接続は未完成。 |
| 負の自己拡大による必要条件 | 非分解束へ平滑化する特殊ファイバーFはdim Ext1(F,F(−1))≥n+1。Atiyah縮約と半連続性の既知原理の帰結。特異なFではH1(End(F)(−1))だけでは足りず、具体的候補への適用は未実施。 |
| 再現資産 | Schwarzenberger条件、Jordan欠損、余次元3局所模型の次数付きExtの厳密計算。数値条件の充足から束の存在を推論しない。 |

接続による分解、対称平方、既存の束の構成、ghost lemma、トーリック還元を本研究の新規成果に数えない。主原稿は独立新規性・公表価値を確認中の研究草稿であり、投稿・公表版の更新を意味しない。

## 次の課題

Tiplerの半安定問題の還元を使い、既知Chern障害を通過する特異な候補について、全変形の局所自由locusを調べる。同定済みの余次元3局所模型から残るchartと大域的twistを復元し、sheaf Extと局所から大域への障害写像を計算する。非同変変形・高次変形を落とさない。P7の孤立cohomology境界の検討は並行課題とする。詳細と到達基準は研究方針を参照。

## 現行資料

| 資料 | 役割 |
| --- | --- |
| [00_research_plan.md](00_research_plan.md) | 現在の評価、目標、次の課題、一般原則・保存許可 |
| [AGENTS.md](AGENTS.md) | 実行・保存・hub更新の指示 |
| [papers/hartshorne.tex](papers/hartshorne.tex) | 主原稿「射影空間上の負の自己延長と有限厚化」 |
| [papers/sections/](papers/sections/) | 一般のAtiyah縮約・射影中心、および全ghost・大域化の証明 |
| [notes/research_notes.md](notes/research_notes.md) | 現在有効な知識と残る接続 |
| [notes/toric_smoothability.md](notes/toric_smoothability.md) | 主線の既知還元、証明済み局所模型、未完成の大域化 |
| [notes/literature.md](notes/literature.md) | 一次資料・定理番号・適用範囲・新規性の確認 |
| [notes/arithmetic_obstructions.md](notes/arithmetic_obstructions.md) | 数値条件の証明と既知結果との比較 |
| [computations/](computations/) | 厳密計算と再現手順 |

## 再現・組版

```sh
python computations/schwarzenberger.py --verify
python computations/jet_defects.py --verify
python computations/local_ext_models.py --verify
latexmk
```

計算はPython3標準ライブラリ。組版にはLuaLaTeX、LuaTeX-ja、latexmk、BibTeX、日本語フォントが必要。repo全体をVS Codeで開きLaTeX Workshopの既定レシピを使う。PDFとSyncTeXはbuild/、Gitでは追跡しない。分割原稿のroot指定は主原稿に合わせてある。

## 検証状態

- 現行のモナド変形単射性、法線係数による分裂次数、c2=4の12次元性を再点検し、今回の一般方向・全負捩り・二重積・反射層による実現の証明も独立点検した。形式証明器による検証ではない。
- Luk–Yau1993 Theorem2.8、Mohan Kumar2003 Theorem2、Tipler v3の該当箇所を一次資料で確認し、既知結果との関係を更新した。個々の具体的結果の新規性は未確定。
- 算術は1687組のChern数、次数48まで・15素数で検算。Jordan欠損は40組のパラメータについて456個の乗法階数を厳密検算した。局所Extは5例・133次数成分・266回の有理数体上の階数計算で商環のHilbert関数と一致した。一般の証明は原稿・ノートにあり、有限検算だけから結論していない。
- LuaLaTeX・BibTeX・latexmkによる24ページのPDFとSyncTeXの生成を確認。最終ログに未定義参照・引用、Overfull/Underfull警告はない。全ページの概観と主要数式ページの拡大表示を確認した。実行環境の標準TeXにはformatと日本語依存の不足があったため、利用可能な補助TeX環境を指定して組版した。通常の完全なTeX Live環境では上記latexmkを用いる。
- VS CodeのUI操作と形式証明器は未実行。トーリック候補の全自己Ext、非同変変形、大域的平滑化の判定は未実行。
