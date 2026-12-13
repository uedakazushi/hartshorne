# 余次元3局所模型の自己 Ext と全トーラス指標

2026-12-13 / v0.1。以下の局所代数の主張には証明を与える。独立した新規性は未確認である。局所自己 Ext、変形の障害写像、大域的な自己 Ext、平滑化の可否を区別する。

## 1. 模型と次数の規約

体 K 上で R=K[x,y,z]、b,c,p≥1 とし、

\[
F=\operatorname{coker}\left(R\xrightarrow{(x,y^b,z^c)^t}R^3\right),
\qquad Q_0=R/(x,y,z^p),
\qquad E=\ker(F\longrightarrow Q)
\]

と置く。F の生成元 g0,g1,g2 に対し、商写像は g0↦q0、g1,g2↦0 である。Q は指標を付けた Q0 であり、以下でその指標を指定する。F は反射的、E は torsion-free で、E**=F である。[トーリック研究ノート](toric_smoothability.md) に Tipler の指定一族との局所的同定と自由解消の証明がある。

三変数の次数を Z³ の標準基底とする。指標 γ の生成元を持つ自由加群を R〈γ〉と書き、一般に M〈γ〉χ=Mχ−γ とする。この記号は導来圏の shift ではない。

\[
\beta_0=(-1,0,0),\qquad\beta_1=(0,-b,0),\qquad
\beta_2=(0,0,-c)
\]

を gi の指標とする。関係 xg0+y^bg1+z^cg2=0 は指標0を持ち、Q=Q0〈β0〉である。E の生成元 (yg0,z^pg0,g1,g2) の指標は

\[
\alpha_0=(-1,1,0),\quad\alpha_1=(-1,0,p),\quad
\alpha_2=(0,-b,0),\quad\alpha_3=(0,0,-c).
\]

自由解消を指標付きで書くと

\[
0\longrightarrow R\langle s\rangle\xrightarrow{u}
\bigoplus_{j=0}^2R\langle r_j\rangle\xrightarrow{A}
\bigoplus_{i=0}^3R\langle\alpha_i\rangle\longrightarrow E\longrightarrow0,
\]

\[
r_0=(-1,1,p),\quad r_1=(0,1,0),\quad r_2=(0,0,p),\quad s=(0,1,p),
\]

\[
u=\begin{pmatrix}x\\-z^p\\y\end{pmatrix},\qquad
A=\begin{pmatrix}
z^p&x&0\\-y&0&x\\0&y^{b+1}&y^bz^p\\0&yz^c&z^{p+c}
\end{pmatrix}.
\]

以下の Ext はこの Z³ 次数を保つ内的 Ext の全次数の直和である。特に、次数χの Hom(R〈α〉,E) は Eχ+α であり、次数0だけを取った Ext ではない。正次数の Ext は原点に支持される有限長加群なので、その全次元は原点での局所化・完備化によって変わらない。

## 2. 自己 Ext の構造と指標

I=(x,y^b,z^c)、m=min(c,p)、Qm=R/(x,y,z^m) と置く。

**定理。** 指標付き加群として

\[
\operatorname{Ext}^2_R(E,E)
\simeq\bigoplus_{i=0}^3Q_0\langle\alpha_i-s\rangle
\tag{1}
\]

である。また完全列

\[
0\longrightarrow T\longrightarrow\operatorname{Ext}^1_R(E,E)
\longrightarrow\operatorname{Ext}^1_R(F,F)\longrightarrow0
\tag{2}
\]

があり、

\[
\operatorname{Ext}^1_R(F,F)
\simeq\bigoplus_{i=0}^2(R/I)\langle\beta_i\rangle,
\tag{3}
\]

\[
\begin{split}
T\simeq {}&Q_0\langle(0,-1,0)\rangle
\oplus Q_0\langle(0,0,-p)\rangle\\
&\oplus Q_m\langle(-1,b,0)\rangle
\oplus Q_0\langle(-1,0,c)\rangle.
\end{split}
\tag{4}
\]

(2) の R 加群としての分裂は主張しない。従って長さは

\[
\boxed{\ell\operatorname{Ext}^1_R(E,E)=3bc+3p+\min(c,p),\qquad
\ell\operatorname{Ext}^2_R(E,E)=4p.}
\tag{5}
\]

### 証明：第二自己 Ext

Hom(−,E) を E の解消へ適用する。最後の写像は u^t なので

\[
\operatorname{Ext}^2(E,E)=\bigl(E/(x,y,z^p)E\bigr)\langle-s\rangle.
\]

A の全成分は J=(x,y,z^p) に属する。従って E/JE は、その四つの生成元の指標を保つ Q0 の自由加群であり、(1) を得る。

### 証明：Hom(E,F) と商への像

Q は余次元3の完全交叉の有限長加群なので Ext^i(Q,R)=0（i<3）である。F の長さ1の自由解消へ Hom(Q,−) を適用すると Hom(Q,F)=Ext^1(Q,F)=0 を得る。従って 0→E→F→Q→0 により

\[
\operatorname{Hom}(E,F)=\operatorname{End}(F).
\]

一方、A は Q 上で零になるので

\[
\operatorname{Hom}(E,Q)=\bigoplus_{i=0}^3 Q_0\langle\beta_0-\alpha_i\rangle.
\]

End(F)→Hom(E,Q) の像を決める。F の任意の自己準同型を自由加群上の3行3列行列 B に持ち上げると、ある a∈R に対して

\[
B(x,y^b,z^c)^t=a(x,y^b,z^c)^t
\]

である。従って第一行の (B00−a,B01,B02) は正則列 (x,y^b,z^c) の Koszul 関係である。その生成元

\[
(y^b,-x,0),\qquad(z^c,0,-x),\qquad(0,z^c,-y^b)
\]

を J を法として見ると、B01∈z^cQ0、B02=0 となる。E の最初の二つの生成元は y または z^p を掛けた g0 なので Q への像は零である。したがって End(F) の像は、第三生成元 g1 に対応する成分の z^cQ0 に含まれる。

逆に、第一行を (0,z^c,-y^b)、残りの行を零とする行列は上の関係列を零にし、F の自己準同型を与える。その R 倍を用いると、この像は正確に z^cQ0 である。従って

\[
T:=\operatorname{coker}\bigl(\operatorname{End}(F)\to\operatorname{Hom}(E,Q)\bigr)
\]

は (4) に一致する。

### 証明：第一自己 Ext の商

F の解消から Ext^1(F,F)=F/IF である。関係列の全成分が I に属するので、これは (3) に一致し、長さは3bcである。

次に F の解消へ Hom(Q,−) を適用する。Ext^2(Q,F) は、Ext^3(Q,R) 上の列 (x,y^b,z^c)^t の核である。Ext^3(Q,R) は一つの指標を付けた Q0 であり、x,y が零となるので、その核は ann_Q0(z^c) の指標付き版である。従って長さは m=min(c,p) である。

0→E→F→Q→0 に Hom(−,F) を適用すると、pd(F)=1 と Ext^1(Q,F)=0 により

\[
0\to\operatorname{Ext}^1(F,F)\to\operatorname{Ext}^1(E,F)
\to\operatorname{Ext}^2(Q,F)\to0.
\]

従って Ext^1(E,F) の長さは3bc+mである。

同じ列へ Hom(E,−) を適用して得る連結写像

\[
\operatorname{Ext}^1(E,Q)\longrightarrow\operatorname{Ext}^2(E,E)
\]

を明示する。Q 上で解消の微分は全て零なので、その源は指標付きの Q0³である。三成分の元 (a,b',c') を F の元 (ag0,b'g0,c'g0) で持ち上げると、u^t による像は

\[
xag_0-z^pb'g_0+yc'g_0
=c'(yg_0)-b'(z^pg_0)-ay^bg_1-az^cg_2.
\]

E/JE で y=0 であるから、この連結写像は四成分表示で

\[
(a,b',c')\longmapsto(c',-b',0,-z^ca)
\tag{6}
\]

となる。従ってその核は第一成分の ann_Q0(z^c)、長さ m である。完全性により Ext^1(E,F)→Ext^1(E,Q) の像は正確にこの核であり、その核の長さは3bcとなる。

他方、E→F を持ち上げる解消の鎖写像は、次数0で

\[
L_0=\begin{pmatrix}y&z^p&0&0\\0&0&1&0\\0&0&0&1\end{pmatrix},
\]

次数1で L1=(0,y,z^p) である。実際、L0A=(x,y^b,z^c)^t L1、L1u=0 が成り立つ。このため Ext^1(F,F)→Ext^1(E,F)→Ext^1(E,Q) は零である。先に得た単射の像と最後の核は、いずれも長さ3bcなので一致する。これは指標付き加群としての一致でもある。

以上を Hom(E,−) の長完全列へ戻すと (2) が得られる。全ての写像の指標は既に指定しているため、(1)–(4) は指標付きの主張である。□

### 全指標の閉じた公式

指標 (a1,a2,a3) を X^a1 Y^a2 Z^a3 と表し、

\[
B_b(Y)=\sum_{i=0}^{b-1}Y^i,\quad
C_c(Z)=\sum_{j=0}^{c-1}Z^j,\quad
P_p(Z)=\sum_{j=0}^{p-1}Z^j,\quad
M_m(Z)=\sum_{j=0}^{m-1}Z^j
\]

と置く。(1)–(4) から

\[
\begin{split}
\operatorname{ch}_T\operatorname{Ext}^1(E,E)
={}&B_b(Y)C_c(Z)(X^{-1}+Y^{-b}+Z^{-c})\\
&+P_p(Z)(Y^{-1}+Z^{-p}+X^{-1}Z^c)
+X^{-1}Y^bM_m(Z),
\end{split}
\tag{7}
\]

\[
\begin{split}
\operatorname{ch}_T\operatorname{Ext}^2(E,E)
=P_p(Z)\bigl(&X^{-1}Z^{-p}+X^{-1}Y^{-1}\\
&+Y^{-b-1}Z^{-p}+Y^{-1}Z^{-c-p}\bigr).
\end{split}
\tag{8}
\]

いずれの式にも指標 (0,0,0) はない。従って局所的なトーラス同変一次変形の接空間は零である。一方、全 Ext^1 は (5) の正の次元を持つので、非同変な一次変形は多数存在する。トーラス同変な剛性を全変形の剛性と同一視してはならない。Ext^2 の非零性だけから、非零の Kuranishi 障害が実際に生じるとも結論しない。

## 3. 指標を全て保持した独立検算

[local_self_ext.py](../computations/local_self_ext.py) は (7)–(8) を行列の構成へ入力しない。まず E の各指標空間を二次元空間 W 内で直接構成し、自由解消へ Hom(−,E) を適用した複体の階数を有理数体上で計算する。その後で、別に列挙した (7)–(8) の係数と比較する。

W の三直線を ℓ0=(1,0)、ℓ1=(0,1)、ℓ2=(−1,−1) と取る。指標χにおける Eχ は、成分ごとの順序を使って

- χ≥α0 または χ≥α1 のとき ℓ0、
- χ≥α2 のとき ℓ1、
- χ≥α3 のとき ℓ2

で張られる部分空間である。従って各 Eχ は0、1、2次元のいずれかであり、単項式の乗法は W 内での包含写像となる。次数χの Hom 複体は

\[
\bigoplus_iE_{\chi+\alpha_i}\xrightarrow{A^t}
\bigoplus_jE_{\chi+r_j}\xrightarrow{u^t}E_{\chi+s}
\]

である。この実際の小行列から H1,H2 を計算する。

### 有限範囲が全指標を含むことの証明

調べる箱は

\[
-1\leq\chi_x\leq0,\qquad
-b-1\leq\chi_y\leq b,\qquad
-c-p\leq\chi_z\leq c+p-1.
\tag{9}
\]

下端より小さい座標があれば、Hom 複体の全項が零になる。

上端については局所化を用いる。E_x は g1,g2、E_y は g0,g2、E_z は g0,g1 を基底とする自由加群である。上記の W 内の表示から、Eχ とその局所化の同じ指標空間は、それぞれ χx≥0、χy≥1、χz≥p のとき一致する。

Hom 複体で現れる生成元指標の最小座標は x方向で−1、y方向で−b、z方向で−cである。従って χx≥1、χy≥b+1、χz≥c+p のいずれかが成り立てば、複体の全項が対応する局所化後の複体と一致する。そこで E は自由なので、正次数の自己 Ext は零である。これで (9) の外の消滅が証明された。有限範囲の完全性を、計算上しばらく零が続いたことから推測しているのではない。

### 実行結果

```sh
python computations/local_self_ext.py --verify
python computations/local_self_ext.py --b 2 --c 2 --p 2 --characters
```

2026-12-13 に19組の (b,c,p) を実行し、3136指標、6272回の厳密な階数評価（うち非空行列2885個）で両自己 Ext の全指標が一致した。既定の19例は p<c、p=c、p>c、b=1、c=1、非対称の幅、bc=2p の例を含む。代表値は次のとおり。

| (b,c,p) | length Ext1(E,E) | length Ext2(E,E) |
| --- | ---: | ---: |
| (1,1,1) | 7 | 4 |
| (2,2,2) | 20 | 8 |
| (2,3,3) | 30 | 12 |
| (3,4,6) | 58 | 24 |
| (4,4,8) | 76 | 32 |

行列の合成が零であることも検査するが、検算の主内容は正次数の核と像の商の次元である。大量の行列出力は保存しない。

## 4. 変形論上の意味と限界

ここで計算したのは局所的な full Ext1(E,E)、full Ext2(E,E) であり、以前の Ext(E,R) とは異なる。特に非同変方向を全て含んでいる。一方、射影空間上の full Ext1(𝓔,𝓔(−1)) へ進むには、各チャートの貼り合わせ、局所 Ext 層の大域切断、局所から大域への写像を計算する必要がある。

この局所型の非平滑化は、自己 Ext の次元や指標0の消滅から導くものではない。最小自由解消の最終写像の成分が3個であることと、1パラメータの族の全空間の次元が4であることを比較する、別の高さによる論証で扱う（[トーリック研究ノート](toric_smoothability.md)）。非同変な一次変形が多く存在することと、この局所特異性を全て取り除く平滑化が存在しないことは両立する。
