# 一次資料・適用範囲・新規性の確認

2026-12-13 / v2.0。以下は実際に確認した資料と、その限界である。分野全体の調査完了や新規性確定を意味しない。

## 原点と近年の状況

- **R. Hartshorne**, *Varieties of small codimension in projective space*, Bull. AMS 80 (1974), 1017–1032。原典のAMS PDFは今回403となり全文取得できていない。分解予想の定式化と完全交叉予想との関係は下記Benoist–Voisin §2.1でも確認した。原典の全議論を今回再検証したとはしない。
- **O. Benoist and C. Voisin**, *On the smoothability problem with rational coefficients*, Rend. Lincei Mat. Appl.36 (2025),393–408, DOI [10.4171/RLM/1076](https://doi.org/10.4171/RLM/1076)。[刊行版PDF](https://ems.press/content/serial-article-files/52561?nt=1)の§2.1–2.3、Proposition3.1、Remark3.3を確認。§2.3 p400は非安定rank2分解の古い証明に重大なギャップがあることを明記する。非安定の場合を解決済みとしない。Proposition3.1 p403は有限CW複体上で指定Chern類の共通倍を実現する位相的rank r束を与える。CP^nではc1=0,c2>0の位相的rank2束が存在するため、位相・整数性だけの一括排除を目指す方針には限界がある。論文の巻年は2025、PDF copyrightは2026である。

## 有限厚化・延長

- **I. Coandă and G. Trautmann**, *The splitting criterion of Kempf and the Babylonian tower theorem*, Comm.Algebra34(7) (2006),2485–2488, DOI [10.1080/00927870600650655](https://doi.org/10.1080/00927870600650655)。[著者原稿 math/0411636](https://arxiv.org/pdf/math/0411636)全文を確認。p1の主定理は m>Σ_(i>0) dim Ext1(E,E(−i)) のとき P^{n+m}への大域的延長から分解を導く。p1–2の補題は、**既に大域的に局所自由な束**の各厚化から超平面への還元がO_H加群として分裂することを仮定する。任意の束の形式延長の存在とは異なる。本稿の欠損公式は同じ二つの完全列の有限次数での比較であり、既知の無限次数判定を新成果として扱わない。
- **G. R. Kempf**, *A criterion for the splitting of a vector bundle*, Forum Math.2 (1990),477–480。書誌と定理の内容はCoandă–Trautmannの原稿で確認したが、Kempf原典全文は今回取得していない。直接の証明入力は確認済みのCoandă–Trautmann補題と通常のcohomologyである。
- **N. Mohan Kumar**, *Vector Bundles on Projective Spaces*, in C. Musili (ed.), *Advances in Algebra and Geometry*, Hindustan Book Agency (2003),185–188, DOI [10.1007/978-93-86279-12-5_15](https://doi.org/10.1007/978-93-86279-12-5_15)。[出版社のプレビュー](https://page-one.springer.com/pdf/preview/10.1007/978-93-86279-12-5_15) pp185–186でTheorem2と証明の大部分を直接確認。**任意の体、n≥2、任意階数**の束について、全てのe>0でH1(P^n,End(E)(−e))=0なら、かつそのときに限り分解する。KempfのP^{n+1}への延長仮定は不要である。証明は異なる二点からの射影引戻しを全厚化上で同一視し、Grothendieck–Lefschetzにより開近傍で同一視して貼り合わせる。プレビュー後のpp187–188と同次束の判定は未取得。したがって「全負twistの消滅から分解」を本研究の新成果とはしない。
- **I. Biswas**, *A criterion for the splitting of a principal bundle over a projective space*, Arch.Math.84 (2005),38–45, DOI [10.1007/s00013-004-1192-y](https://doi.org/10.1007/s00013-004-1192-y)。出版社の書誌とabstractを直接確認したが本文は未取得。複素数体、n≥2、reductive Gについて、全k≥1でH1(ad(E_G)(−k))=0であることと一径数部分群への構造群の還元を同値にする。GL_rの場合は上記負twist判定に対応する。主束への一般化も既知である。
- **G. V. Ravindra and A. Tripathi**, *Grothendieck-Lefschetz and Noether-Lefschetz for bundles*, Proc.AMS149(12) (2021),5025–5034, DOI [10.1090/proc/15519](https://doi.org/10.1090/proc/15519)。[著者公開の刊行版](https://www.cs.umsl.edu/~girivaru/rt5.pdf) §1.2 pp5026–5027で、Kempfの延長仮定をMohan Kumarが除いたことと二つの射影による証明を確認。Theorem4は滑らかな超曲面dim≥3でH1とH2の全負twist消滅を分解と同値にする。Theorem5は滑らかな完全交叉dim≥3、全次数>1でH1の負twistとH2の全twist消滅を仮定する。これらを射影空間上のH1のみの判定と混同しない。
- **L. Bădescu**, *Infinitesimal extensions of rank two vector bundles on submanifolds of small codimension*, [arXiv:1412.4746](https://arxiv.org/pdf/1412.4746)。Theorem2.4、Proposition2.1、Theorem3.1の記述を確認。滑らかなX⊂P^NでdimX≥(N+3)/2≥4、rank2束の一次近傍への延長と、十分高いtwistの切断の零点の正規束列の分裂を関係付ける。非線形埋め込みであり、線形射影による自動延長の議論をそのまま適用できない。

## Atiyah類・一方向の接続

- **M. F. Atiyah**, *Complex analytic connections in fibre bundles*, Trans.AMS85(1) (1957),181–207, DOI [10.1090/S0002-9947-1957-0086359-5](https://doi.org/10.1090/S0002-9947-1957-0086359-5)。[AMS原典](https://www.ams.org/journals/tran/1957-085-01/S0002-9947-1957-0086359-5/S0002-9947-1957-0086359-5.pdf) §2、Theorems1–2 pp187–188の標準完全列と接続存在の障害類、§4 Theorem5 p195の主束とvector bundleの障害類の符号関係を直接確認。Atiyah類そのものや、ベクトル場との縮約が微分作用素の持上げを測る機構を本研究の新成果とはしない。
- **H. S. Luk and S. S.-T. Yau**, *Cohomology and splitting criterion for holomorphic vector bundles on CP^n*, Math.Nachr.161 (1993),233–238, DOI [10.1002/mana.19931610117](https://doi.org/10.1002/mana.19931610117)。[著者公開の原典](https://jag.math.tsinghua.edu.cn/Publications/PureMath/63.pdf)のTheorem2.8と証明 pp235–236を直接確認。n≥2でC^{n+1}の原点を除いた空間上の正則束が**一つの座標方向に正則な接続**を持つと、1≤i≤n−1のcohomologyが全て消える。証明は有限次元の中間cohomology上で座標乗法xと方向微分Dが[D,x]=1を満たすことを利用する。Theorem2.9はCP^n上でH1(End(E)(k))の全整数kに対する消滅から分解を導く。Theorem3.3はrank2の弱い方向正則性を扱う。
- **S. S.-T. Yau and F. Ye**, *Several splitting criteria for vector bundles and reflexive sheaves*, Pacific J.Math.266(2) (2013),449–456, DOI [10.2140/pjm.2013.266.449](https://doi.org/10.2140/pjm.2013.266.449)。[著者公開の刊行版](https://jag.math.tsinghua.edu.cn/Publications/PureMath/288.pdf) TheoremA、Theorem1.8、Definition2.2、p452のLuk–Yau Theorem2.8への参照を確認。複素射影空間上の束について、点からの射影引戻しがその点を越えて局所自由に延長すると分解する。Theorem1.8はMohan Kumarの負twist判定を引用する。

本稿で扱うδ_E:H0(T_{P^n}(−1))→H1(End(E)(−1))について、非零方向の核が存在すると、次数−1の微分作用素から穿孔アフィン錐上に一方向の接続が得られる。したがって**複素数体上でのδ_Eの単射判定はLuk–Yau Theorem2.8の直接の帰結として位置付ける**。標数0の有限次元次数付きcohomology上で交換子のトレースを取る代数的証明と、射影中心を変えた際の厚化類の差の公式を現行原稿で与えるが、同じ形の単射・二中心判定が既刊文献にないとは未確認である。特にH1(End(E)(−1))=0という単一twist判定を、先行研究から独立した新しい原理として宣伝しない。一般のn≥7のrank2束でこの消滅を示す議論は得ていない。

## Toric退化とsmoothability

- **C. Tipler**, *Stable toric sheaves. I: Chern classes*, [arXiv:2510.14651v3](https://arxiv.org/abs/2510.14651v3)（v1:2025-10-16、v3:2026-09-28）。[v3全文](https://arxiv.org/html/2510.14651v3)とPDFを確認した。以下の定理番号はv3による。書誌はこの版に固定し、刊行版の巻号・頁・DOIを未確認のまま補わない。

Proposition2.6は滑らかな偏極toric多様体上で、指定Hilbert多項式のGieseker半安定束の存在を、同じ多項式をもつ**smoothableなGieseker半安定toric torsion-free sheaf**の存在と同値にする。Corollary2.7はP^n上のChern類による定式化、Proposition2.8はrank2半安定の場合をc1=0へ還元する。これは半安定の場合の還元であり、非安定束の問題も自動的に解決するものではない。

Corollary3.6はP^n（n≥3）上のrank2 reflexive toric sheafについてc3=0と局所自由性を同値にする。従って高次Chern類を消した非分解候補の探索はreflexive hullだけでは足りず、その商Q=E**/Eが本質的である。Corollary1.6はq=codim(Q)について、(i)n≥4かつq≥4、または(ii)n≥3、q=2、Qの次元filtrationの純粋商Q_{n−3}(Q)=0かつE半安定、なら非smoothableとする。**q=3の場合はこの系では排除されない**。ここでQ_{n−3}は単なる支持の集合ではなく、本文で定義されたtorsion filtrationの商である。

Theorem1.9（本文Proposition6.4）は各n≥3に対して正整数mを与え、全t>0について安定rank2 toric torsion-free sheaf E_tを構成し、

\[
c(E_t)=1+(2mt+1)H+(m^2t^2+2mt)H^2
\]

を満たす。したがってc_i=0（i≥3）かつΔ=4c2−c1²=4mt−1>0の候補が全次元にある。適切に割り切れるtの選択でSchwarzenbergerの整数性制約にも適合するが、**これらの局所自由へのsmoothabilityは証明されていない**。Theorems1.7–1.8はP4・P5でより具体的な族を与える。§6.5末尾は変形理論の解析を今後の課題としている。数値条件とtoric sheafの存在のみをHartshorne予想の反例と扱わない。

本研究で検討する余次元3の局所表示・Extと大域的smoothabilityの関係は、Tiplerの構成自体とは区別する。局所一次変形に平滑化方向がないことだけから、より高次に始まる平滑化や特異点の移動を排除したとは結論しない。

## Cohomology・syzygy・monad

- **G. Horrocks**, *Vector bundles on the punctured spectrum of a local ring*, Proc.LMS(3)14 (1964),689–713, DOI [10.1112/plms/s3-14.4.689](https://doi.org/10.1112/plms/s3-14.4.689)。出版社の書誌を確認。全中間cohomologyの消滅による分解判定を使用し、その具体的使用はCoandă–Trautmann p2でも確認した。原典の全証明を今回読み直したとはしない。
- **E. G. Evans and P. Griffith**, *The syzygy problem*, Ann.Math.114 (1981),**323–333**, DOI [10.2307/1971296](https://annals.math.princeton.edu/1981/114-2/p04)。後続文献の323–353という頁表示は採用しない。原論文全文は未取得。著者による [1983年の別証明](https://assets.cambridge.org/97805212/71257/excerpt/9780521271257_excerpt.pdf)、*Commutative Algebra: Durham 1981*, LMS LNS72,2–11 のp8の定理を確認。体を含む局所環上の有限射影次元のk-syzygyでrank<kなら自由。束への適用はノートで導出した。著者自身の [Oberwolfach 21/1981報告](https://oda.mfo.de/bitstream/handle/mfo/1134/full-text.pdf?isAllowed=y&sequence=1) p7でもrank r<nの束への系を確認。
- **L. Ein**, *Generalized null correlation bundles*, Nagoya Math.J.111 (1988),13–24, DOI [10.1017/S0027763000000970](https://doi.org/10.1017/S0027763000000970)。[刊行版PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/0D1DD431C96C1B8E03C4C034F1C6E65C/S0027763000000970a.pdf/generalized-null-correlation-bundles.pdf) の式(0.1)、(1.1.c)、Proposition1.1、§2を確認。本稿のP3の束はa=b=0,c=dの場合であり、構成とH1の完全交叉Artin環による記述は既知。§2のEnd束と変形の計算と今回の負twist・固定射影の厚化分裂との重なりは、引き続き精査する。
- **A. Tikhomirov, S. Tikhomirov, D. Vasiliev**, *Construction of stable rank 2 vector bundles on P3 via symplectic bundles*, [arXiv:1804.07984v2](https://arxiv.org/abs/1804.07984)（2018-04-24）。MPGの[一次アーカイブ](https://pure.mpg.de/pubman/item/item_3152429_2/component/file_3152430/arXiv%3A1804.07984.pdf)を対象とした全文検索でp8の式(41)–(45)を確認。PDF直接取得は403で、今回この原稿全体を再読したとはしない。Le Potierの方法として、端階数1の交代形式付きモナドから対称平方の三項モナドとH1の完全列を構成する。従って本稿の対称平方の機構そのものは既知。今回の負twistへの適用、固定射影の法線係数との一致、正確な厚化分裂次数を寄与候補として切り分ける。引用されるLe Potier原典は未取得。
- **I. Coandă**, *Infinitely stably extendable vector bundles on projective spaces*, [arXiv:0907.4040](https://arxiv.org/pdf/0907.4040)。Theorem1 p2は内側cohomologyの全消滅、全項が直線束の和の三項monad、無限安定延長可能性を同値にする。Lemma2 pp2–3は超平面での消滅伝播。Theorem7 p6はH1の最小生成元数とH2による有限安定延長上界を与える。ノートの支持集合公式はその基本的制限列の帰結として扱う。
- **N. Mohan Kumar, C. Peterson, A. P. Rao**, *Monads on projective spaces*, Manuscripta Math.112 (2003),183–189, DOI10.1007/s00229-003-0389-x。内側cohomologyのない非分解束のrank≥n−1という入力はCoandă原稿での引用・適用を確認。KPR原典全証明は未取得。rank2、n≥4では全項が直線束の和の三項monadによる非分解束の構成は不可。一般のBeilinson複体や非分解中間項を排除する主張ではない。
- **F. Malaspina and A. P. Rao**, *Rank two bundles on P^n with isolated cohomology*, Bull.LMS55 (2023),2493–2504, DOI [10.1112/blms.12877](https://doi.org/10.1112/blms.12877)、[原稿](https://arxiv.org/pdf/2202.00304)。刊行版Theorem3.6はk>1、n≥4kの孤立型(n,k)を排除。Corollary3.5はn≥8かつH^i_*=0（3≤i≤n−3）なら分解。Proposition2.3はn≥6のrank2非分解束で一つでも内側cohomologyが消えると最小monadの中間項に直線束因子がないことを述べる。原稿版と刊行版の定理番号を混ぜない。
- **G. Fløystad**, *Monads on projective space*, [arXiv:math/9806147](https://arxiv.org/pdf/math/9806147)。主定理p1の線形複体の存在条件は左射の層としての単射と部分束としての単射を区別する必要がある。rank落ちの条件を確認せず高次元rank2束が得られると結論しない。

## 導来圏における非検出性

- **M. Ballard, D. Favero, L. Katzarkov**, *Orlov spectra: bounds and gaps*, [arXiv:1012.0864v3](https://arxiv.org/pdf/1012.0864)（2013-10-14）。Definition2.10 p9は部分圏Iに関するghostを定義し、Lemma2.12・2.17は生成時間との関係を扱う。Example2.24 p13は点のskyscraperの接ベクトルから、局所自由層に関するghostを与える。従ってghostという概念・幾何学的存在一般は既知。本稿の寄与候補は安定束から負twistへの明示延長、実際の厚化との関係、c2=4の全不可視空間の正確な評価列による記述である。

## 古典幾何・数値条件

- **P. Ellia, D. Franco, L. Gruson**, *Smooth divisors of projective hypersurfaces*, Comment.Math.Helv.83 (2008),371–385, DOI [10.4171/CMH/128](https://doi.org/10.4171/CMH/128)、[刊行版](https://content.ems.press/assets/public/full-texts/serials/cmh/83/2/1654/online/10.4171-cmh-128.pdf)。Theorem3.9（p382）は標数0、n≥4の滑らかな余次元2部分多様体について、次数nの超曲面に含まれれば完全交叉と述べる。n<6ではsubcanonicalを仮定し、n≥6ではその仮定は自動的。従って非完全交叉なら最小包含次数s≥n+1。Corollary3.11はn≥8でs≥3n/2へ改善する。§3末尾 pp383–384の数論的Claimは、rank2束がP^n上に存在すれば任意の素数p<nについて判別式がmod pで平方（零を含む）であること。算術ノートのs=0の場合はこの既知条件である。
- **J. Park**, *Some remarks on smooth projective varieties of small degree and codimension*, Math.Z.312 (2026),article74, [刊行版全文](https://link.springer.com/article/10.1007/s00209-026-03965-1)、DOI10.1007/s00209-026-03965-1（2026-02-12公開）。Theorem1.2を確認：滑らかな非退化複素射影多様体の**次元n・余次元e**について、n≥2e+1かつ d≤((n+e²−2e+2)²/2)^(1/3)+2 なら完全交叉。Theorem1.1はn≥4・e=2のFanoまたはCalabi–Yauの場合のBallico–Chiantiniの定理の別証明。ここでのnはambient projective dimensionではない。最新の一般解決を意味しない。
- Feder–Gitler、Granja、Samsonowiczとその訂正の正確な式・一次リンク・確認範囲は [算術ノート第8節](arithmetic_obstructions.md) を参照。特に原論文の誤った剰余類リストを使わない。

## 主原稿の新規性を確認する次の範囲

Atiyah縮約・一方向接続についてLuk–Yauとの直接の依存関係を明示した上で、射影中心に依存する一次厚化類と二中心判定の正確な既出範囲を確認する。Kempf、Mohan Kumar、Coandă–Trautmannの有限段階の精密化、Lefschetz/Jordan型とcohomology module、冪引き戻しnull-correlationの既存研究も引き続き照合する。法線係数による分裂次数と安定束の不可視な延長は、既存のモナド変形論・ghostの一般論と重複する部分を区別する。高次元への次の接続候補はTiplerの余次元3の商をもつtoric層の変形障害と、Malaspina–Raoのn≥4k境界である。原稿に完全証明を書いたことや検索で一致する題名がなかったことを、新規性の証明としない。
