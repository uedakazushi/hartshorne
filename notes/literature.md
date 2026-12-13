# 一次資料・適用範囲・新規性の確認

2026-12-13 / v2.2。以下は実際に確認した資料と、その限界である。分野全体の調査完了や新規性確定を意味しない。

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

- **C. Tipler**, *Stable toric sheaves. I: Chern classes*, [arXiv:2510.14651v3](https://arxiv.org/abs/2510.14651v3)（v1:2025-10-16、v3:2026-09-28）。[v3全文](https://arxiv.org/html/2510.14651v3)と[PDF](https://arxiv.org/pdf/2510.14651v3)を確認した。刊行版は *Journal of the Institute of Mathematics of Jussieu*, First View, 1–52、2026-12-02オンライン公開、DOI [10.1017/S1474748026102254](https://doi.org/10.1017/S1474748026102254)であることを[出版社の記事ページ](https://www.cambridge.org/core/journals/journal-of-the-institute-of-mathematics-of-jussieu/article/stable-toric-sheaves-i-chern-classes/B678F6696FB7B7BF9D3E8D5A3579B928)の書誌データと[FirstView一覧](https://www.cambridge.org/core/journals/journal-of-the-institute-of-mathematics-of-jussieu/firstview)で確認した。以下の**定理番号・本文頁はv3**による。刊行版の本文・定理番号は未照合であり、巻号は補わない。

Proposition2.6は滑らかな偏極toric多様体上で、指定Hilbert多項式のGieseker半安定束の存在を、同じ多項式をもつ**smoothableなGieseker半安定toric torsion-free sheaf**の存在と同値にする。Corollary2.7はP^n上のChern類による定式化、Proposition2.8はrank2半安定の場合をc1=0へ還元する。これは半安定の場合の還元であり、非安定束の問題も自動的に解決するものではない。

Corollary3.6はP^n（n≥3）上のrank2 reflexive toric sheafについてc3=0と局所自由性を同値にする。従って高次Chern類を消した非分解候補の探索はreflexive hullだけでは足りず、その商Q=E**/Eが本質的である。Corollary1.6はq=codim(Q)について、(i)n≥4かつq≥4、または(ii)n≥3、q=2、Qの次元filtrationの純粋商Q_{n−3}(Q)=0かつE半安定、なら非smoothableとする。**q=3の場合はこの系では排除されない**。ここでQ_{n−3}は単なる支持の集合ではなく、本文で定義されたtorsion filtrationの商である。

Theorem1.9（本文Proposition6.4）は各n≥3に対して正整数mを与え、全t>0について安定rank2 toric torsion-free sheaf E_tを構成し、

\[
c(E_t)=1+(2mt+1)H+(m^2t^2+2mt)H^2
\]

を満たす。したがってc_i=0（i≥3）かつΔ=4c2−c1²=4mt−1>0の候補が全次元にある。適切に割り切れるパラメータでSchwarzenbergerの整数性制約にも適合する。Tipler自身はこれらの平滑化を示しておらず、v3 §6.5末尾 p42は変形理論を今後の課題としている。v3本文・参考文献と刊行版の参考文献に、以下のPerrinおよびXuemiao Chenの論文への参照は見当たらない。

本研究では、Proposition6.2の証明で指定された旗に沿う構成の局所加群を同定し、**その具体的な代表層**の平滑化不能を示す。これは同じChern類のすべての層、別のelementary injectionの経路、またはすべての余次元3候補を排除する主張ではない。関係する既知の局所障害は次項のChen Lemma3.10に既に現れる。

### Perrinの還元的極限の必要条件

- **N. Perrin**, *Déformations de fibrés vectoriels sur les variétés de dimension 3*。[arXiv:math/0112199v1](https://arxiv.org/pdf/math/0112199)（2001-12-19）の本文を取得して確認した。刊行情報は *Manuscripta Mathematica*116(4) (2005),449–474、DOI [10.1007/s00229-004-0537-y](https://doi.org/10.1007/s00229-004-0537-y)である。出版社による書誌は確認したが、以下の番号・頁は**2001年原稿**による。

原稿の設定は、代数閉体上の滑らかな射影3次元多様体X、階数2のtorsion-free半安定層のモジュライM_X(0,c2,0)、剰余体を含むDVR A上の平坦族である。Definition1.2 p3の「還元的な変形」は、全空間上の正次数の**層Ext**が一様化元πで消されることを意味する。Q=E**/Eの台が空間方向に被約であるという条件ではない。

Theorem2.4 p7（IntroductionのTheorem0.2）は、還元的なベクトル束の極限に対して

\[
0\longrightarrow Q\xrightarrow{i}\mathcal Ext^1_X(E,\mathcal O_X)
\longrightarrow\mathcal Ext^3_X(Q,\mathcal O_X)\longrightarrow0
\]

を与える。Lemma2.1 p6は還元性を仮定せず、全空間の $T_i=\mathcal Ext^i(\mathcal E,\mathcal O)$ について

\[
Q\simeq\ker(\pi:T_1\to T_1),\qquad
\mathcal Ext^2_X(E,\mathcal O_X)\simeq T_2/\pi T_2,
\]
\[
0\to T_1/\pi T_1\to\mathcal Ext^1_X(E,\mathcal O_X)
\to\ker(\pi:T_2\to T_2)\to0
\]

を示す。従って還元性を落としてTheorem2.4の同じ短完全列をそのまま使うことはできない。

Theorem2.6 pp8–9（Theorem0.3）はさらに、任意の連接層Gについて、双対解消のスペクトル系列から得られる写像の合成

\[
\mathcal Hom(Q,G)\to\mathcal Hom(E^{**},G)
\xrightarrow{\psi}\mathcal Ext^2(\mathcal Ext^1(E,\mathcal O_X),G)
\xrightarrow{\mathcal Ext^2(i,G)}\mathcal Ext^2(Q,G)
\]

の消滅を要求する。Proposition2.9 p10によりG=Qでの検査へ帰着できる。一方、Theorem2.3 p7の対称自己双対性・theta characteristicとTheorem2.8 pp9–10の追加障害は純1次元の特異台を仮定するので、点特異点の局所模型に直接用いない。

**本研究の局所模型との比較（上記定理からの代数的計算）。** Rを3次元正則局所環、A0=R/(x,y^b,z^c)、Q=R/(x,y,z^p)とする。局所的に行列式を自明化してPerrinの双対列を比較すると、Qは完全交叉Artin Gorenstein加群なので、還元的平滑化の必要条件は

\[
0\longrightarrow Q\longrightarrow A0\longrightarrow Q\longrightarrow0
\]

となる。長さの一致bc=2pだけでは足りない。A0からQへの全射にはc≥pが必要で、bc=2pと併せるとb≤2。この短完全列が存在するのは、b=1,c=2pまたはb=2,c=pの場合に限り、実際それぞれ核(z^p)、核(y)がQに同型になる。この検査は還元的な平滑化に関する必要条件にすぎず、通過した二つの場合も本稿の高さによる障害で排除される。Perrinの射影的設定をすべての局所族にそのまま置き換えたと主張せず、局所的な比較と、下記Chenの一般の局所定理を区別する。

### Chenの点特異点の障害と本研究との重なり

- **X. Chen**, *Point Singularities and Bubbling in Degenerations of Rank-Two Bundles on Threefolds*, [arXiv:2606.25110v1](https://arxiv.org/abs/2606.25110v1)（2026-06-23）。[PDF](https://arxiv.org/pdf/2606.25110)のDefinition2.1、Theorem2.3、Remark2.4、§2.3、Proposition3.1とその証明、Lemma3.10、Remark3.13を直接確認した。以下はこの版の番号・頁である。

複素3次元球B上の階数2torsion-free層Cが、原点だけで非局所自由であり、B×Δ上で一般ファイバーがベクトル束となる族の中心ファイバーであるとする。Theorem2.3 p6（証明 pp12–14）は

\[
\ell\mathcal Ext^1_B(C,\mathcal O_B)
=2\,\ell(C^{**}/C)>0
\]

を与える。Perrinの意味での還元性は不要であり、Remark2.4 pp6–7がこの違いを明記する。非自由な階数2反射層の孤立点特異点は平滑化できないという帰結も含まれる。Remark3.13 p25には、パラメータの分岐によって全空間のExtがtで消えなくなる平滑化が明記されている。従って還元性を任意の平滑化の自動的性質と扱ってはならない。

**直接重なる先行例はLemma3.10 pp23–24である。** そこで

\[
F_{\min}=\operatorname{coker}(\mathcal O_B
\xrightarrow{(z_1,z_2,z_3^2)^t}\mathcal O_B^3)
\]

の長さ1商q(e1)=1、q(e2)=q(e3)=0の核は平滑化不能と証明されている。本研究の(b,c,p)=(1,2,1)そのものである。証明では核の4生成元を族へ持ち上げ、第1 syzygyである階数2反射層の孤立特異点の平滑化不能に帰着する。Lemma3.10自体はExt長さ1とCorollary2.15を使うが、Theorem2.3を使えば同じsyzygyの機構は本研究の全パラメータに適用できる。この一般化は本研究側の導出であり、Chenが同じパラメータ族の式を明記したという意味ではない。

比較のため、Proposition3.1 pp17–18と§3.2 pp19–21は、F=coker(f1,f2,f3²)^tからO/(f1,f2,f3)への**第3生成元を1へ送る**商の核の平滑化を構成する。これは5生成元、Betti数(5,4,1)の模型であり、本研究の4生成元、Betti数(4,3,1)の模型とは異なる。従って反射包、商の長さ、さらにbc=2pという長さの釣合いだけでは平滑化は決まらず、実際の商写像が重要である。太った点商一般を平滑化不能とする主張も誤りである。

- **X. Chen**, *Point Singularities and Local Third Chern Classes for Rank-Two Torsion-free Sheaves on Threefolds*, [arXiv:2607.01402v1](https://arxiv.org/abs/2607.01402v1)（2026-07-01）。[PDF](https://arxiv.org/pdf/2607.01402)のDefinition2.1 p5、Theorem2.3 pp6–7、Corollary2.5 p7を直接確認した。孤立点特異点に対してc3(C,x)=ℓExt1(C,O)_x−2ℓ(C**/C)_xを定義し、全特異点が固定した内側の球に含まれる階数2の平坦族で、その総和が不変であることを示す。本模型ではこの不変量はbc−2pとなる。bc=2pのとき、この数値障害自体は消えるため、以下の生成元による障害と区別する。

### 高さの標準入力と今回の適用範囲

- **The Stacks Project**, [Proposition10.60.9, Tag00KQ](https://stacks.math.columbia.edu/tag/00KQ)と[Lemma10.60.12, Tag0BBZ](https://stacks.math.columbia.edu/tag/0BBZ)の本文・証明を確認。d次元Noether局所環の定義イデアルには少なくともd個の生成元が必要であり、r生成イデアルの極小素イデアルの高さはr以下である。これは標準的なKrullの高さ定理で、本研究の新しい一般原理ではない。

本研究の局所模型の最小自由解消は(4,3,1)、最後の列は(x,−z^p,y)^tである。平坦DVR族へ持ち上げると、正則4次元局所環上のExt2は3生成イデアルJによる巡回商になる。一般ファイバーの局所自由性はt∈√Jを要求し、特殊ファイバーの孤立性はJ+(t)が極大イデアルに準素的であることを要求する。この二つから高さ4の3生成イデアルが必要になり、上の既知定理に反する。ここでは還元性・同変性・一次変形への制限は不要である。証明と局所同定は[トーリック研究ノート](toric_smoothability.md)および[現行主原稿](../papers/hartshorne.tex)を参照する。

Tipler v3のProposition6.2の証明 pp36–38では、最初の錐σ3=〈ρ0,ρ1,ρ2〉における局所表示は、そこに含まれる三つの幅だけに依存する。従ってcρ0=1、cρ1=b>0、cρ2=c>0、p3=p>0なら、その他の幅が非零でも本模型となる。指定の旗に沿う余次元4以上の修正はUσ3に影響しない。以下の表はこの**特定の構成代表**への適用を整理したものである。

| Tipler v3の族 | 幅の選択 | p3 | 確認箇所 |
| --- | --- | --- | --- |
| Theorem1.7のE_t（P4） | (1,6t,6t,0,0) | 18t² | §6.3 p39 |
| Theorem1.7のF_t（P4） | (1,T,T,T,0), T=4t+3 | T²(T+3)/2 | §6.3 pp39–40、式(51) |
| Theorem1.8（P5） | (1,120t,120t,0,0,0) | 7200t² | §6.4 p41、式(56) |
| Theorem1.9・Proposition6.4（P^n） | (1,mt,mt,0,…,0) | m²t²/2 | §6.5 pp41–42 |

Theorem1.7のF_tでは、選んだ横断模型のbc−2p3=−T²(T+2)が既に非零であり、Chenの点ごとの長さの必要条件にも反する。他の三つの族はbc=2p3を満たすので、長さの必要条件だけでは除外できず、商写像・4生成元に依存する障害が必要になる。

**既知・今回の成果・未確認を分ける。** 点特異点の長さの必要条件、4生成元から第1 syzygyを使う平滑化障害の最小例、Krullの高さ定理は既知である。今回の寄与候補は、Tiplerの指定構成の横断加群を明示的に同定し、上記の族を全パラメータ・任意の平坦DVR変形について一括して排除する適用である。この具体的適用と同じ結論を述べた一次資料は今回の検索では見つからなかったが、新規性は未確定とする。Tiplerの存在定理やChern計算とは矛盾せず、一般のHartshorne予想・同じChern類をもつ別の層・別の商写像の平滑化は残る。

## 平方因子型、四次元の修正、Horrocks–Mumfordデータ

Chen2026 Proposition3.1・3.5の局所行列は既知である。本研究ではその行列の次数をそろえて射影空間上の平坦族とし、n≥4で残るExt層・Fittingイデアルを計算した。c4=−5ab(b+1−a)はこの具体的な複体の公式であり、全反射層の公式ではない。一般化を妨げる明示的反例は [反射層ノート](fourfold_reflexive_counterexample.md) にある。

ChenLocalChern2026のDefinition2.1、Theorem2.3、Corollary2.5は**三次元の孤立点特異性を持つtorsion-free層の族**に対する局所第三Chern類を扱う。四次元の曲線特異台と有限長修正へそのまま適用できない。§4.2、Lemma4.8の自己双対複体の議論も確認した。四次元では有限長修正Tとその双対Ext4(T,R)の長さが相殺し、この整数障害は補正を検出しない。また横断切断D/wDにはann_T(w)という有限長torsionが生じるため、そのtorsion-free商だけの負のc3で元のDを排除する議論は成立しない。具体式は [余次元4の修正ノート](codimension_four_modifications.md) を参照する。

- **G. Horrocks and D. Mumford**, *A rank 2 vector bundle on P4 with 15,000 symmetries*, Topology12 (1973),63–81, DOI [10.1016/0040-9383(73)90022-0](https://doi.org/10.1016/0040-9383(73)90022-0)。[Mumford公開の原典PDF](https://www.dam.brown.edu/people/mumford/alg_geom/papers/1973a--Rk2BdleP%5E4-NC.pdf)の§2 pp67–70で局所自由なrank2束Hの構成、p70でc(H)=1+5H+10H²を確認。§4、式(4.5) p73および表p74でH0(H(n))=0（n≤−2）を確認した。従ってH(−3)はslope-stableでChern類(−1,4,0,0)を持つ。本研究の非平滑化層と同じHilbert多項式を持つbundle locusが非空であることへの入力であり、束の構成を本研究の成果としない。
- **C. T. Simpson**, *Moduli of representations of the fundamental group of a smooth projective variety I*, Publ.Math.IHÉS79 (1994),47–129。[原典PDF](https://www.numdam.org/article/PMIHES_1994__79__47_0.pdf)のTheorem1.21 pp71–72、Lemma1.24と(4)・(5)の証明p73を直接確認。固定Hilbert多項式の射影的モジュライ、Quotのgood quotient、安定部分の幾何学的商、étale局所的な普遍層を与える。今回の可約性の証明はQuot上の普遍商と曲線選択を使い、coarse moduli全体に普遍層があるとは仮定しない。
- **N. Manolache**, *On the normal bundle to abelian surfaces embedded in P4(C)*, INCREST Preprint Series in Mathematics34/1985, June1985。[著者機関の原稿](https://imar.ro/~increst/1985/34_1985.pdf)のProposition2、印刷p9（PDF第11頁）を確認。HM束を含む**安定ベクトル束の**モジュライ成分が24次元でHM軌道に沿って滑らかであること、軌道も24次元であることを述べる。全torsion-free Giesekerモジュライの既約性の主張ではない。刊行書誌は未確認なので原稿として引用する。
- **W. Decker**, *Das Horrocks–Mumford-Bündel und das Modul-Schema für stabile 2-Vektorbündel über P4 mit c1=−1,c2=4*, Math.Z.188 (1984),101–110, DOI [10.1007/BF01163877](https://doi.org/10.1007/BF01163877)。出版社書誌を確認したが本文は購読壁により未取得。DOI末尾BF01163878は末尾p110の訂正追記であり、本文を読んだことにしない。Decker–SchreyerのHM束の一意性に関する仕事も関連するが、その全証明の確認は残る。

本研究ではa=2,b=4の平方因子型からW=V(x0,x1²,x2²,x3⁵)への商を取り、その核の−5捩りが安定・Chern類(−1,4,0,0)・非平滑化であることを証明した。これにより**全torsion-free層の固定Hilbert多項式のGiesekerモジュライが可約**であることが従う。上記の安定束の開部分についての結果とは対象が異なる。この具体的層・非平滑化・可約性と一致する先行結果は今回確認した一次資料には見つからなかったが、新規性は未確認のままとする。原稿の証明と先行研究上の新規性を区別する。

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

現在の主な照合対象は、HM束と同じHilbert多項式を持つ全torsion-freeモジュライの可約性、余次元4の商のTor判定、およびTiplerの指定構成への局所障害の一括適用である。HM束だけを分類する結果と、全torsion-free層のモジュライの成分を分類する結果を区別する。新しい商写像へ進む際には、Chenの平滑化可能な模型とPerrinの必要条件を比較し、次元と特異台の仮定を照合する。Atiyah縮約・二中心判定、Kempf型有限段階の精密化、法線係数による分裂次数と不可視な拡大についても、既知の一方向接続・モナド変形論・ghostの一般論との差を保持する。Malaspina–Raoのn≥4k境界は別の接続候補として残る。原稿に完全証明を書いたことや検索で一致する題名がなかったことを、新規性の証明としない。
