# トーリック退化と局所自由性の障害

2026-12-13 / v0.1。証明済みの局所代数と、未完成の大域的接続を区別する。

## 既知の還元

Tipler, *Stable toric sheaves. I: Chern classes*, [arXiv:2510.14651v3](https://arxiv.org/html/2510.14651v3), Proposition 2.6・Corollary 2.7 は、指定 Chern polynomial を持つ複素射影空間上の Gieseker 半安定束の存在を、同じデータを持つ smoothable な Gieseker 半安定トーリック torsion-free 層の存在に還元する。Proposition 2.8 は階数2の半安定な問題を c1=0 に還元する。非自明な排除対象では Δ=4c2−c1²>0 を要求する。

非安定な束の問題は残る。トーリックな局所自由層の分解定理から、非反射的 torsion-free 層の平滑化不能を結論してはならない。Corollary 1.6 の Chern 障害を通過する候補も Theorem 1.9 によって全次元で存在する。詳細な仮定・確認範囲は [文献ノート](literature.md) を参照する。

## 局所代数の完全計算

以下は独立の局所代数命題である。Tipler の各 multifiltration・大域的 twist との同一視は未完成であり、同論文の構成すべてに適用したとはしない。

体 K 上で R=K[x,y,z] またはその原点での局所化、b,c,p≥1 と置く。

\[
F=\operatorname{coker}(R\xrightarrow{(x,y^b,z^c)^t}R^3),\qquad Q=R/(x,y,z^p).
\]

F の生成元を g0,g1,g2 とし、g0↦1、g1,g2↦0 という全射 F→Q の核を E とする。

**命題（証明済み、新規性未確認）。** E は階数2の torsion-free 加群で E**=F。自由解消は

\[
0\longrightarrow R\xrightarrow{u}R^3\xrightarrow{A}R^4\longrightarrow E\longrightarrow0,
\quad u=\begin{pmatrix}x\\-z^p\\y\end{pmatrix},\quad
A=\begin{pmatrix}z^p&x&0\\-y&0&x\\0&y^{b+1}&y^bz^p\\0&yz^c&z^{p+c}\end{pmatrix}.
\]

さらに

\[
\operatorname{Ext}^1_R(E,R)\simeq R/(x,y^b,z^c),\qquad
\operatorname{Ext}^2_R(E,R)\simeq R/(x,y,z^p)
\]

で、長さはそれぞれ bc と p である。

**証明。** F は原点以外で局所自由で、原点では長さ1の自由解消により深さ2なので反射的。E⊂F、F/E は有限長だから E は torsion-free で E**=F である。E の生成元は (yg0,z^p g0,g1,g2)。関係 (a,d,e,f) について ay+dz^p=qx、e=qy^b、f=qz^c となる q がある。正則列 (y,z^p,x) の Koszul 関係より (a,d,q) は (z^p,−y,0)、(x,0,y)、(0,x,z^p) で生成されるので、関係は A の三列で生成される。Au=0 であり、Av=0 の最初の二行から v=(xr,−z^pr,yr) と分かるので、上の列は完全である。

双対化すると Ext2 は u^t の余核である。ker u^t は Koszul 関係 v1=(z^p,x,0)、v2=(-y,0,x)、v3=(0,y,z^p) で生成され、唯一の関係は yv1+z^p v2−xv3=0。A^t の像は v1,v2,y^b v3,z^c v3 で生成される。従って Ext1 は v3 を生成元、x,y^b,z^c を関係とする巡回加群。長さは単項式基底から従う。□

d=lcm(b,c)、deg x=d、deg y=d/b、deg z=d/c、deg gi=0 とすれば、Ext1 の生成元は次数−d、Ext2 の生成元は次数−(d+d/b+pd/c)。これは大域的な twist をまだ決定しない。

**限界。** bc=2p でも smoothability の証明・反証ではない。求めたのは Ext(E,R) であり、変形の接空間 Ext1(E,E) や Kuranishi 写像ではない。局所特異点の移動と、射影空間全体で特異台を消す変形を区別する。

## 次の具体的課題

1. Tipler Proposition 6.2 の一族の affine chart の加群・transition map を復元し、上の模型との一致範囲を証明する。
2. 全 torus weight を保持して sheaf Ext1(E,E)、sheaf Ext2(E,E) を計算し、非同変変形も扱う。
3. Ext1_X(E,E)→H0(X,sheaf Ext1(E,E)) と障害写像を計算する。一次方向の不在だけから平滑化不能を結論せず、高次・ramified parameter の変形も扱う。
4. 既知 Chern 障害を通過する一族で、形式変形全体の局所自由 locus の空性、または特異台の残存を証明する。それまでは新しい分解範囲・平滑化不能定理とは呼ばない。

N. Perrin, *Déformation de fibrés vectoriels sur les variétés lisses de dimension trois*, arXiv:math/0112199 の必要条件は比較対象だが、現在は本文未取得で具体的定理を証明に用いていない。

主原稿の `ghosts-and-globalization` 節は、P2 の c2=4 の開集合で、全一次ghostが形式厚化へ延長できても、同じ二項解消の P3 への持上げは c3=12 の反射層になることを示す。この特定の構成の局所自由性の障害を、ghost自体の内在的な障害や Tipler の候補の平滑化障害と同一視しない。


## 負の自己拡大の次元による平滑化の必要条件

**位置づけ。** 以下は、主原稿 `thm:atiyah-negative-injection`（Luk–Yau の既知の接続原理の代数的帰結）と、導来 Hom の通常の半連続性を組み合わせた計算可能な判定である。新しい分解範囲を主張するものではない。Tipler の候補に対する数値計算・排除はまだ実施していない。

**命題。** A を標数0の体上の離散付値環、特殊点を s、一般点を η とし、n≥2 とする。p:Y=P^n_A→Spec A 上の連接層 𝓕 が A 上平坦で、特殊ファイバー F が torsion-free、一般ファイバー E が直線束の直和でないベクトル束であると仮定する。このとき

\[
\dim_{\kappa(s)}\operatorname{Ext}^1_{\mathbb P^n_{\kappa(s)}}(F,F(-1))
\ \geq\
\dim_{\kappa(\eta)}\operatorname{Ext}^1_{\mathbb P^n_{\kappa(\eta)}}(E,E(-1))
\ \geq n+1.
\]

従って、F の Chern データがどの直線束の直和の Chern データとも一致せず、かつ

\[
\dim\operatorname{Ext}^1(F,F(-1))<n+1
\]

なら、F を局所自由な層へ平滑化するこのような平坦族は存在しない。体拡大やパラメータの分岐を許しても同じ必要条件が残る。

**証明。** A は正則なので Y も正則であり、連接層 𝓕 は perfect である。従って

\[
C=Rp_*R\mathcal Hom_Y(\mathcal F,\mathcal F(-1))
\]

は A 上の perfect complex で、その形成は任意の導来基底変換と両立する。ここでは perfect な第一変数と、A 上平坦で proper な台を持つ第二変数に対する [Stacks Project, Lemma 36.30.7, Tag 0A1J](https://stacks.math.columbia.edu/tag/0A1J) を適用している。𝓕 の A 上の平坦性により導来ファイバーは通常のファイバーと一致し、perfect な第一変数について導来 Hom は基底変換と両立するため、t=s,η に対して

\[
C\otimes_A^{\mathbf L}\kappa(t)
\simeq
R\Gamma\!\left(\mathbb P^n_{\kappa(t)},
 R\mathcal Hom(\mathcal F_t,\mathcal F_t(-1))\right)
\]

となる。この同型の **次数1** のコホモロジーが、上の大域的な Ext1 である。

C を有限生成自由 A 加群の有界複体で表す。ファイバーでの次数1のコホモロジーの次元は

\[
\operatorname{rank}_A C^1
 -\operatorname{rank}_{\kappa(t)}d^0_t
 -\operatorname{rank}_{\kappa(t)}d^1_t
\]

であり、行列の階数は特殊化で増えない。従って特殊ファイバーの Ext1 次元は一般ファイバー以上である。これは perfect complex のコホモロジー次元の上半連続性（[Stacks Project, Lemma 36.31.1, Tag 0BDI](https://stacks.math.columbia.edu/tag/0BDI)）の直接の行列による証明でもある。一方、E は非分解束なので主原稿 `thm:atiyah-negative-injection` によって一般ファイバーの次元は n+1 以上となる。

平坦な射影族では Hilbert 多項式が保存され、P^n 上ではこれが K0 類、従って Chern データを決める。よって F と同じ Chern データを持つ分解束が存在しなければ、局所自由な一般ファイバーは必ず非分解であり、示した不等式に反する。体拡大で Ext 次元は変わらず、分岐後にも同じ議論が適用できる。□

**階数2への直接の適用。** 分解束 O(a)⊕O(b) は

\[
c_1=a+b,\qquad c_2=ab,\qquad 4c_2-c_1^2=-(a-b)^2\leq0
\]

を満たす。従って Δ=4c2−c1²>0 は分解束を排除する。特に、半安定な階数2候補を c1=0、c2>0 に正規化して調べる場合、分解束なら b=−a、c2=−a²≤0 となるため、上の排除条件は自動的に満たされる。この判定自体の証明には F の半安定性を必要としない。

**計算すべき量。** 特殊ファイバーが特異なとき、ここで用いるのは full Ext1(F,F(−1)) であり、H1(End(F)(−1)) だけではない。局所から大域へのスペクトル系列の低次数部分は

\[
0\longrightarrow H^1(\mathcal Hom(F,F(-1)))
\longrightarrow\operatorname{Ext}^1(F,F(-1))
\longrightarrow H^0(\mathcal Ext^1(F,F(-1)))
\longrightarrow H^2(\mathcal Hom(F,F(-1)))
\]

となり、特異点に支持された局所 Ext が寄与し得る。有限局所自由解消から RΓRHom を計算し、その次数1の全次元を求める必要がある。トーラス不変部分だけの次元や、上節の Ext(E,R) の長さではこの判定を実行したことにならない。次元が n+1 以上であった場合には、この判定だけから平滑化の可否は決まらない。
