# トーリック修正の大域表示と局所型の選別

2026-12-13 / v0.2。指定した構成の表示を証明する。平方因子型の斉次平坦族は主原稿で構成するが、高次元の非分解束の存在は主張しない。

## 1. 三つの正の幅を持つ flag 構成の全体表示

S=k[x0,…,xn]、n≥3、b,c≥1 とする。初期反射層を

\[
0\longrightarrow\mathcal O\xrightarrow{(x_0,x_1^b,x_2^c)^t}
\mathcal O(1)\oplus\mathcal O(b)\oplus\mathcal O(c)
\longrightarrow\mathcal F\longrightarrow0
\]

とする。これは Tipler, [arXiv:2510.14651v3](https://arxiv.org/html/2510.14651v3), §6.2 の幅 (1,b,c,0,…,0)、三直線相異なる場合の反射層である。三直線の非零ベクトルを定数倍して和を零に取る。三つの局所生成元 x0^(−1)ℓ0、x1^(−b)ℓ1、x2^(−c)ℓ2 とその唯一の関係が上の表示を与える。原点錐での余核は射影空間上で反射的であり、特異台は V(x0,x1,x2)。

非負整数 p3,…,pn を与え、P_(k−1)=Σ_(i=3)^(k−1) p_i（P2=0）とする。単項式を

\[
m_3=1,\qquad m_k=\prod_{i=3}^{k-1}x_{i-1}^{p_i}\quad(4\le k\le n)
\]

で定め、

\[
J_{\boldsymbol p}=(x_0,x_1,
 m_3x_2^{p_3+1},m_4x_3^{p_4+1},\ldots,
 m_{n-1}x_{n-2}^{p_{n-1}+1},m_nx_{n-1}^{p_n})
\]

と置く。n=3 では途中の項はなく J=(x0,x1,x2^p3)。零の p_i による冗長生成元は許す。全ての p_i が零なら J=S である。J は x_n に依存しない単項式イデアルなので irrelevant ideal に関して飽和している。

**命題（指定した flag 構成との同定）。** Tipler Proposition 6.2 において σ_k=〈ρ0,…,ρ_(k−1)〉 を選び、各段階で p_k 回の修正を行った層は

\[
\mathcal E_{\boldsymbol p}
=\ker\left(\mathcal F\longrightarrow
\widetilde{S/J_{\boldsymbol p}}(1)\right)
\]

である。射は O(1) 成分からの自然な商写像で、O(b),O(c) 成分を零へ送る。

**証明。** 関係の第一成分は x0 で J に入るため、写像は F 上に降りる。S/J の単項式基底は、互いに交わらない次のブロックに分かれる：

\[
m_kx_{k-1}^{j}\,k[x_k,\ldots,x_n],
\qquad 3\le k\le n,\quad0\le j<p_k.
\]

これは、x0=x1=0 の単項式を x2 の指数から順に比較すれば直接従う。最初に指定値と異なる指数が p_i より小さい場合、その指数が所属ブロックを決め、それ以前の指数は p_i と等しい。最初に指定値と異なる指数が指定値より大きい場合は J に入り、全て等しい最後の単項式も終端生成元により J に入る。

k 番目のブロックで失われる横断重みは (−1,0,p3,…,p_(k−1),j)。これは Proposition 6.2 の修正重みそのもので、残りの座標が非負である範囲へ延びる。前段階を含めて順に取った商には、

\[
\mathcal O_{V(x_0,\ldots,x_{k-1})}(1-P_{k-1}-j)
\]

という因子を持つ filtration がある。各 toric chart で式(46)の重み空間と修正後の重み空間を再現するため、同変層として一致する。□

従って Q=F/E の K0 類と Chern character は完全に分かり、

\[
[Q]=\sum_{k=3}^n\sum_{j=0}^{p_k-1}
[\mathcal O_{\mathbb P^{n-k}}(1-P_{k-1}-j)],
\]

\[
\operatorname{ch}(\mathcal E_{\boldsymbol p})
=e^H+e^{bH}+e^{cH}-1
-\sum_{k=3}^n e^{(1-P_{k-1})H}
(1-e^{-H})^{k-1}(1-e^{-p_kH})
\quad\bmod H^{n+1}.
\]

特に c1=1+b+c、c2=b+c+bc、c3=bc−2p3。全高次 Chern 類を消す構成では p3=bc/2>0 である。しかし主原稿の最終シジジーによる障害により、これらの指定した層は全て平滑化不能である。Chern 多項式が同じ別の層の不存在は意味しない。既に排除済みのこの一族について、全自己 Ext の大域計算を平滑化の判定目的で続ける必要はない。

## 2. 同じ反射包・同じ商の長さでも、局所型は選び直せる

局所環 R=k[x,y,z]_(x,y,z) 上で c=2a とし、

\[
F=\operatorname{coker}(x,y^b,z^{2a})^t.
\]

第一生成元から R/(x,y,z^(ab)) へ射影した核は、商の長さ ab が正しいにもかかわらず、Betti 数 (4,3,1) の障害で平滑化不能である。

一方、**第三生成元**から

\[
F\longrightarrow Q_{\mathrm{sq}}=R/(x,y^b,z^a)
\]

へ射影した核 C は、Chen, [arXiv:2606.25110v1](https://arxiv.org/pdf/2606.25110), Proposition 3.1・3.5 の f1=x、f2=y^b、f3=z^a の場合であり、局所的に平滑化可能である。この存在結果を本研究の新成果としない。商の長さはやはり ab だが、射と局所加群の構造が異なる。

この C の最小自由解消の Betti 数は (5,4,1)。Chen の族では最終列が

\[
(x,y^b,z^a,0)^t\quad\rightsquigarrow\quad(x,y^b,z^a,t)^t
\]

と変わり、t を可逆にすると分裂する。4成分なので4次元の局所環で零次元の欠陥を許し、前の3成分の高さ障害を通過する。

**斉次化による大域化は構成できる。** δ=b+1−a≥0のとき、第四成分tをλg、deg g=δ、g|L≠0と置くと、主原稿 `thm:homogeneous-square-family` の平坦族を得る。n=3では一般ファイバーは束。n≥4、δ>0ではD=V(x0,x1^b,x2^a,g)が非空であり、一般ファイバーはDに特異性を持つ反射層となる。その二つの局所Ext層はO_D(−a)、O_D(δ)、Fitt2はI_D³である。DのサイクルはabδH⁴だが、Fittingスキームのサイクルは15abδH⁴であり、両者を混同しない。一般ファイバー自体もd=q=4の高さ障害で平滑化不能。δ=0の境界では一般ファイバーはO(a+1)⊕O(2a−1)に分解する。

## 3. 置換模型を射影空間へ置いたときの Chern 類

n≥3 とし、上の初期反射層で c=2a とする。完全交叉

\[
Z=V(x_0,x_1^b,x_2^a)\subset\mathbb P^n
\]

を取り、第三成分からの射を使って

\[
\mathcal C=\ker(\mathcal F\longrightarrow\mathcal O_Z(2a))
\]

とする。これは大域的に定義されたトーリック torsion-free 層で、F が slope-stable なら C も slope-stable である。実際、商の支持の余次元は3なので c1 と slope は変わらず、C の任意の正階数部分層は F の部分層でもある。三つの幅が (1,2a,2a) で三直線が相異なる場合、Tipler の安定性判定の三つの狭義三角不等式を満たす。

**命題（Chern 類）。** 存在する次数の範囲で

\[
c_1=1+b+2a,\qquad c_2=b+2a+2ab,\qquad c_3=0,
\]

\[
c_4=5ab(a-b-1),\qquad
c_5=-ab(a-b-1)(10a-7b-7).
\]

**証明。** Z の Koszul 解消を O(2a) で捩ると、K0 で

\[
\begin{split}
[\mathcal C]={}&[\mathcal O(1)]+[\mathcal O(b)]
+[\mathcal O(2a-1)]+[\mathcal O(2a-b)]+[\mathcal O(a)]
+[\mathcal O(a-1-b)]\\
&-[\mathcal O]-[\mathcal O(2a-1-b)]
-[\mathcal O(a-1)]-[\mathcal O(a-b)].
\end{split}
\]

従って全 Chern 類は

\[
c(\mathcal C)=
\frac{(1+H)(1+bH)(1+(2a-1)H)(1+(2a-b)H)
(1+aH)(1+(a-1-b)H)}
{(1+(2a-1-b)H)(1+(a-1)H)(1+(a-b)H)}
\quad\bmod H^{n+1}.
\]

この積を展開すれば表示式を得る。□

b=2a の安定な系列では c4=−10a²(a+1)。従って n≥4 でこの C をそのまま平滑化することは Chern 類によって排除される。余次元4の商で、そのcycle classが p4 H^4 であるものの核を取ると、c4 は 6p4 増える。線形な余次元4軌道閉包に支持される場合、p4 はその一般点での長さである。従って c4 を消すには p4=(5/3)a²(a+1) が必要となる。a=2ではp4=20、a=3ではp4=60である。

係数−5はこの複体のK0類に固有である。[反射層の反例](fourfold_reflexive_counterexample.md)ではc4=−21、両局所Extの長さ4であり、一般の反射層でc4=−5·length Ext2とはならない。

## 4. 次の作業

余次元4の完全交叉商T=R/(x,y^s,z^q,w^r)について、定数係数の商写像のTor2比較を決定した。比較が階数1なら核の最終解消はR→R⁴となり、再び高さ障害で平滑化不能となる。完全証明は主原稿 `thm:codim-four-tor-obstruction`、追加の局所計算と残る場合は [修正ノート](codimension_four_modifications.md) を参照する。

a=2,b=4のCに対し、W=V(x0,x1²,x2²,x3⁵)、Yg2→1によるC→O_Wの核をDとすると、E=D(−5)は安定でChern類(−1,4,0,0)を持つ。局所Betti数(6,7,4,1)から非平滑化が従い、HM束と同じHilbert多項式の全Giesekerモジュライの可約性を得る。主原稿 `thm:hm-chern-nonsmoothable`, `cor:hm-moduli-reducible` が証明の正本。新規性は未確認。a=3,b=6でもW=V(x0,x1⁵,x2³,x3⁴)の長さ60の修正が同じ判定で排除される。

次はTor2比較が零の商を調べる。g0、g1からの商と、a,b>1のcurvilinear商では最終項がR→R⁵となり、高さ障害だけでは決まらない。最終列の第五成分を変形パラメータへ持ち上げる際に、中間微分との整合条件を解くことが具体的な着手点である。三次元の局所第三Chern類による方法を、切断で現れるtorsionを捨てて適用しない。局所平滑化・高次Chern消滅・大域平滑化を引き続き別々に扱う。
