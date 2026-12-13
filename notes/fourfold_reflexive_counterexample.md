# 余次元4の欠陥長から第四 Chern 類を決められない例

2026-12-13 / v0.1。以下の構成と計算には自己完結した証明を与える。構成自体の新規性は主張しない。目的は、平方因子型で得られる係数 −5 を一般の階数2反射層へ拡張しないための反例を保持することである。

## 1. 主張と位置づけ

標数0の代数閉体 k 上の X=ℙ⁴ とする。X 上に slope-stable な階数2反射層 𝓔 で、特異台が一点 P のみであり、

\[
c_1(\mathcal E)=0,\qquad c_2(\mathcal E)=2H^2,\qquad
c_3(\mathcal E)=0,\qquad c_4(\mathcal E)=-21H^4,
\tag{1}
\]

\[
\ell\mathcal E xt^1_X(\mathcal E,\mathcal O_X)
=\ell\mathcal E xt^2_X(\mathcal E,\mathcal O_X)=4
\tag{2}
\]

を満たすものがある。従って、余次元4にのみ特異点を持つ階数2反射層一般について

\[
c_4(\mathcal E)=-5\,
\ell\mathcal E xt^2_X(\mathcal E,\mathcal O_X)\,H^4
\tag{3}
\]

とはいえない。右辺は本例では −20H⁴ である。

ここでの Ext は構造層を第二変数とする **局所 Ext 層** であり、自己 Ext や大域 Ext 群ではない。また、長さ4は Ext 加群そのものの長さであり、その Fitting イデアルが定義するスキームの長さという意味ではない。

[平方因子型の大域模型](toric_global_models.md) の c4=−5ab(b+1−a) は、そこで指定した複体の K0 類から得られる正しい公式である。本例は、その公式の適用範囲を限定する。一般の余次元4の反射層について、c4 の符号や平滑化可能性を分類するものではない。

## 2. 明示的な複体

X の斉次座標を [x0:x1:x2:x3:x4] とし、

\[
P=[0:0:0:0:1],\qquad
A=\begin{pmatrix}
x_0&0&x_0+x_2\\
0&x_2&x_0+x_2
\end{pmatrix},\qquad
B=\begin{pmatrix}
x_1&0&x_1+x_3\\
0&x_3&x_1+x_3
\end{pmatrix}
\]

と置く。定数行列

\[
J=\begin{pmatrix}0&I_3\\-I_3&0\end{pmatrix}
\]

を用いて、

\[
\beta=[A\mid B]:\mathcal O_X^6\longrightarrow\mathcal O_X(1)^2,
\qquad
\alpha=J\beta^t:
\mathcal O_X(-1)^2\longrightarrow\mathcal O_X^6
\tag{4}
\]

と定める。ABᵗ の二つの非対角成分は、ともに (x0+x2)(x1+x3) なので ABᵗ=BAᵗ である。従って βα=ABᵗ−BAᵗ=0 である。

\[
\mathcal K=\ker\beta,\qquad
\mathcal Q=\operatorname{coker}\beta,\qquad
\mathcal E=\mathcal K/\operatorname{im}\alpha
\tag{5}
\]

と置く。β は P では全成分が零になるため、(4) は X 全体で右端が全射のモナドではない。𝓠 を含めて計算することが、以下の Chern 類を得るために必要である。

### P の外での階数

ある点で β の二つの行に (s,t)≠(0,0) という一次従属関係があるとする。その六つの成分から

\[
s x_0=s x_1=0,\qquad t x_2=t x_3=0,
\qquad(s+t)(x_0+x_2)=(s+t)(x_1+x_3)=0
\tag{6}
\]

を得る。s,t がともに非零なら最初の四式だけで x0=x1=x2=x3=0 である。一方だけが非零なら、残りの二式も用いて同じ結論を得る。従って β の階数が2未満となる点は P のみである。

α の階数も β の階数と等しい。従って α は層として単射であり、X∖{P} 上では 𝓚 は階数4の束、𝓔 は階数2の束となる。𝓠 は P に支持される。

## 3. 右端の余核の長さ

アフィン開集合 x4≠0 で x_i/x4 を再び x_i と書き、P での局所環を

\[
R=k[x_0,x_1,x_2,x_3]_{(x_0,x_1,x_2,x_3)},
\qquad \mathfrak m=(x_0,x_1,x_2,x_3)
\]

とする。Q=𝓠P の二つの生成元を a,b とすると、β の列が与える関係は

\[
x_0a=x_1a=x_2b=x_3b=0,
\qquad x_2a+x_0b=0,\qquad x_3a+x_1b=0.
\tag{7}
\]

後ろの二式は、元の第三列・第六列の関係から前の四式を引いたものである。

\[
p=x_2a=-x_0b,\qquad q=x_3a=-x_1b
\]

と置く。例えば x0p=x2(x0a)=0、x1p=x2(x1a)=0、x2p=−x0(x2b)=0、x3p=−x0(x3b)=0 であり、q についても同様である。従って 𝔪²Q=0 である。

生成元 a,b の次数を0とする斉次表示で、次数0には関係がない。次数1の八つの単項式に対し、(7) の六つの関係は線形独立なので、次数1の商は p,q を基底とする二次元空間である。これで

\[
Q=\langle a,b,p,q\rangle_k,
\qquad \operatorname{Hilb}(Q;t)=2+2t,
\qquad\ell_R Q=4
\tag{8}
\]

を得る。特に Q≠0 である。斉次表示のこの次数は、局所環での表示を検算するための補助的な次数であり、X 上の線束の twist と混同しない。

## 4. 反射性と局所 Ext

𝓘=im β と置くと、

\[
0\to\mathcal I\to\mathcal O_X(1)^2\to\mathcal Q\to0,
\qquad
0\to\mathcal K\to\mathcal O_X^6\to\mathcal I\to0,
\tag{9}
\]

\[
0\to\mathcal O_X(-1)^2\xrightarrow{\alpha}\mathcal K
\to\mathcal E\to0
\tag{10}
\]

が完全である。

P で (9) に深さ補題を適用すると depth IP=1、depth KP=2 を得る。(10) から depth EP≥2 である。𝓔 は P の外では束なので、もし torsion 部分層を持つならその支持は P のみである。しかし depth EP≥2 の加群は非零の有限長部分加群を持たない。従って 𝓔 は torsion-free かつ S2 であり、滑らかな X 上で反射的である。

次に Ext を求める。四次元正則局所環 R 上の有限長加群 Q に対し

\[
\operatorname{Ext}^i_R(Q,R)=0\quad(i<4),\qquad
\ell\operatorname{Ext}^4_R(Q,R)=\ell Q=4.
\tag{11}
\]

これは剰余体 k の四変数 Koszul 解消により Ext^i_R(k,R)=0（i<4）、Ext^4_R(k,R)≅k であることから、Q の組成列と長完全列を用いて従う。

(9) を双対化すると

\[
0\to\mathcal O_X(-1)^2\xrightarrow{\beta^t}
\mathcal O_X^6\to\mathcal K^\vee\to0,
\tag{12}
\]

\[
\mathcal E xt^1_X(\mathcal K,\mathcal O_X)=0,
\qquad
\mathcal E xt^2_X(\mathcal K,\mathcal O_X)
\simeq\mathcal E xt^4_X(\mathcal Q,\mathcal O_X)
\tag{13}
\]

を得る。さらに (10) を双対化して

\[
\mathcal E xt^1_X(\mathcal E,\mathcal O_X)
=\operatorname{coker}\bigl(\mathcal K^\vee
\longrightarrow\mathcal O_X(1)^2\bigr),
\]

\[
\mathcal E xt^2_X(\mathcal E,\mathcal O_X)
\simeq\mathcal E xt^2_X(\mathcal K,\mathcal O_X)
\simeq\mathcal E xt^4_X(\mathcal Q,\mathcal O_X)
\tag{14}
\]

となる。(12) の全射を用いると、最初の余核は αᵗ の余核に等しい。αᵗ=−βJ で J は可逆なので

\[
\mathcal E xt^1_X(\mathcal E,\mathcal O_X)\simeq\mathcal Q.
\tag{15}
\]

(8)、(11)、(14)、(15) から (2) が従う。特に 𝓔 は P で局所自由ではなく、その非局所自由台は正確に {P} である。

## 5. K0 類と Chern 類

(9)–(10) から

\[
[\mathcal E]=6[\mathcal O_X]
-2[\mathcal O_X(-1)]-2[\mathcal O_X(1)]+[\mathcal Q]
\quad\text{in }K_0(X).
\tag{16}
\]

長さ4の 𝓠 は組成列を持つので [𝓠]=4[𝓞P] である。点 P の Koszul 解消から ch(𝓞P)=H⁴ となり、

\[
c(\mathcal Q)=1-24H^4\quad\text{in }\mathbb Z[H]/(H^5)
\tag{17}
\]

を得る。ここでは、余次元4の有限長層について ch4=ℓ·H⁴、c4=−3!ℓ·H⁴ という関係を用いた。

(16) に Chern 類の乗法性を適用すると

\[
\begin{split}
c(\mathcal E)
&=\frac{1-24H^4}{(1-H)^2(1+H)^2}\\
&=(1-24H^4)(1+2H^2+3H^4)\\
&=1+2H^2-21H^4.
\end{split}
\tag{18}
\]

これが (1) である。余核 𝓠 を除いた仮想類

\[
6[\mathcal O_X]-2[\mathcal O_X(-1)]-2[\mathcal O_X(1)]
\]

の第四 Chern 類は 3H⁴ であり、𝓠 が −24H⁴ を加える。平方因子型の仮想類の第四 Chern 類と、その欠陥長との特殊な関係を、(16) にそのまま移すことはできない。

## 6. 安定性

β の六つの列は、大域切断の写像

\[
k^6\longrightarrow H^0(X,\mathcal O_X(1)^2)
\]

に関して線形独立である。実際、第一成分の x2,x3 の係数から第三列・第六列の係数が零となり、残る四列の係数も直ちに零となる。従って H0(𝓚)=0 である。

H1(𝓞X(−1))=0 と (10) より H0(𝓔)=0 を得る。𝓔 は階数2、c1=0 の反射層であり、もし slope を0以上にする階数1部分層があれば、その二重双対 𝓞X(d)（d≥0）から 𝓔 への非零射が、反射性により余次元2以上の集合を越えて延長する。従って H0(𝓔(−d))≠0 である。非零の次数 d の多項式を掛けると、torsion-free 性により H0(𝓔)≠0 となり矛盾する。よって 𝓔 は slope-stable である。

## 7. 確認した範囲

上記は行列、深さ補題、有限長加群の Ext、K0 類を用いた証明であり、有限例の数値計算からの推測ではない。補助的に有理数体上で β の斉次成分の階数を独立計算し、Q の次数0,1,2,3でそれぞれ商次元2,2,0,0を確認した。次数2以降の一般の消滅は (7) の積の計算で証明している。

本例は、非自由台の余次元、階数、c3=0、両局所 Ext の長さを固定するだけでは、平方因子型の c4=−5·欠陥長という式を導けないことを示す。新規性の文献比較、形式証明器による確認、および全ての余次元4局所型の分類は行っていない。
