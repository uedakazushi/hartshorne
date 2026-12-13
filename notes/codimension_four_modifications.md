# 余次元4の商と局所平滑化

2026-12-13 / v0.1

このノートは平方因子型の層に対する余次元4の修正を扱う。一般定理の証明は [主原稿の該当節](../papers/sections/square-modifications.tex) の `thm:codim-four-tor-obstruction`、`thm:hm-chern-nonsmoothable`、`cor:hm-moduli-reducible` を正本とする。ここでは比較写像の読み方、残る候補、三次元の方法を適用できない理由を記す。原稿の証明と先行研究上の新規性は別であり、具体的成果の新規性は未確認である。

## 1. 商写像に依存する第二Tor

四次元正則局所環を

\[
R=K[x,y,z,w]_{(x,y,z,w)},\qquad X=x,\quad Y=y^b,\quad Z=z^a
\]

とする。平方因子型の加群は

\[
F=\operatorname{coker}(R\xrightarrow{(X,Y,Z^2)^t}R^3),\qquad
C=\ker(F\longrightarrow R/(X,Y,Z)),
\]

ただし商は第三生成元を1へ送る。Cの生成元を

\[
v_0=g_0,\quad v_1=g_1,\quad v_2=Xg_2,\quad v_3=Yg_2,\quad v_4=Zg_2
\]

と並べる。これは斉次変形の行列の行を逆順にしたものなので、計算を照合するときは順序に注意する。

\[
T=R/(x,y^s,z^q,w^r),\qquad 1\le s\le b,\quad 1\le q\le a,\quad r\ge1
\]

とし、非零の定数ベクトルλによる商 $v_i\mapsto\lambda_i$ の核を $D_T$ とする。全ての関係の係数がT上で零なので、これらの商は実際に定義される。ここで扱う定数係数の商に対する判定を、任意の商写像に拡張したとはしない。

### 比較写像の還元

\[
\epsilon_s=\begin{cases}1&s=b,\\0&s<b,\end{cases}\qquad
\epsilon_q=\begin{cases}1&q=a,\\0&q<a\end{cases}
\]

と置く。Koszul基底を $(e_x,e_y,e_z,e_w)$ と取ると、第一Torの比較写像は次の行列で計算できる。

\[
\overline f_1=
\begin{pmatrix}
0&-\lambda_4&\lambda_3&\lambda_0\\
\epsilon_s\lambda_4&0&-\epsilon_s\lambda_2&\epsilon_s\lambda_1\\
-\epsilon_q\lambda_3&\epsilon_q\lambda_2&0&\epsilon_q\lambda_4\\
0&0&0&0
\end{pmatrix}.
\]

第二Torの像は

\[
\epsilon_s\lambda_4\,e_x\wedge e_y
-\epsilon_q\lambda_3\,e_x\wedge e_z
+\epsilon_s\epsilon_q\lambda_2\,e_y\wedge e_z
\]

である。各階数をρ1、ρ2とすれば

\[
\beta(D_T)=(8-\rho_1,\ 10-\rho_1-\rho_2,\ 5-\rho_2,\ 1),\qquad
\operatorname{Ext}^3_R(D_T,R)\simeq T.
\]

座標射影の場合は次の表となる。

| 1へ送る生成元 | ρ1 | ρ2が1となる条件 |
| --- | --- | --- |
| $v_0=g_0$ | 1 | なし |
| $v_1=g_1$ | $\epsilon_s$ | なし |
| $v_2=Xg_2$ | $\epsilon_s+\epsilon_q$ | $s=b$ かつ $q=a$ |
| $v_3=Yg_2$ | $1+\epsilon_q$ | $q=a$ |
| $v_4=Zg_2$ | $1+\epsilon_s+\epsilon_q$ | $s=b$ |

ρ2=1なら最終自由加群の写像は $R\to R^4$。その四成分が生成するイデアルは、Ext3のannihilatorである $(x,y^s,z^q,w^r)$ に等しい。四次元の特殊ファイバーでは極大イデアルに準素的である一方、DVR上の全空間では四生成イデアルだけで五次元の閉点に支持を閉じ込められない。この高さ障害は非同変変形とパラメータの分岐も排除する。

ρ2=0なら最後は $R\to R^5$ となる。高さ障害を通過しただけで、平滑化可能と分かったわけではない。

## 2. Horrocks–Mumfordデータでの具体的な結論

P4上でa=2、b=4とし、

\[
W=V(x_0,x_1^2,x_2^2,x_3^5),\qquad \ell(W)=20
\]

への商を $Yg_2\mapsto1$ により取る。この生成元の斉次解消での成分はOなので、商の対象は実際に$\mathcal O_W$である。核をDとすると、E=D(−5)は安定torsion-free層でChern類が(−1,4,0,0)となる。局所的にはs=2、q=a=2、r=5であり、ρ1=2、ρ2=1、Betti数は(6,7,4,1)である。従ってEは任意のDVR族で束へ平滑化しない。

同じChern類の安定束として正規化Horrocks–Mumford束が存在する。固定Hilbert多項式

\[
P(t)=\frac{t^4+8t^3-t^2-68t-60}{12}
\]

のtorsion-free GiesekerモジュライMでは、束の開集合Uは非空だが、[E]はその閉包に属さない。従ってMは可約であり、[E]を通る既約成分は全てUと交わらない。

ここでcoarse moduli全体の普遍層は仮定しない。c1=−1、rank=2により半安定は安定となり、安定Quotのgood quotientの各fiberは単一軌道である。Uの逆像の閉包が群不変な閉集合であることと曲線選択を使い、もし[E]が閉包に入ればQuotの普遍商から実際のDVR平滑化を取り出せる。主原稿に完全な議論を置いた。

これは全torsion-freeモジュライに関する結論であり、安定ベクトル束だけの開部分の既約性についての既存研究とは対象が異なる。連結性、各成分の次元、成分の完全分類は未決定である。既知性の照合範囲は [文献ノート](literature.md) を参照する。

## 3. 次に調べる候補

優先するのはρ2=0となる商である。

- g0またはg1からの商は、上の全ての完全交叉Tに対してρ2=0となる。
- a,b>1でcurvilinear商 $T=R/(x,y,z,w^r)$ を取ると、εs=εq=0となり、全ての定数係数の商でρ2=0となる。このときρ1は $(\lambda_0,\lambda_3,\lambda_4)\ne0$ なら1、それ以外なら0である。
- a=2、b=4のP4模型では必要な長さは20である。まずこのChern類で局所変形を構成し、既存の束の退化との関係を検査する。高次元へ進む場合は、第五以上のChern類の補正も別途必要になる。

ρ2=0の場合もExt3はTである。最終列の五成分のうち冗長な成分を変形パラメータに置き換えるだけでは複体は得られない。隣接する中間微分との積が零となる条件、平坦性、一般ファイバーの全ての非自由点の消滅を併せて満たす必要がある。現時点では、この整合条件の解も一般的な排除も得ていない。局所的な平滑化を得た場合に初めて貼り合わせと大域変形障害へ進む。

## 4. 三次元の局所Chern類を四次元へ移す際の障害

Chenの局所第三Chern類の定理は三次元・孤立点・torsion-free族の定理である。原典・定理番号・確認範囲は [文献ノート](literature.md) のChenLocalChern2026を参照する。以下は本模型についての代数的計算であり、同文献に四次元版が証明されているという意味ではない。

### 横断切断には有限長torsionが現れる

上のCは三次元の平方因子型をw方向へ延長した加群なので、wはC上で非零因子である。$0\to D_T\to C\to T\to0$ をw=0へ制限すると

\[
0\longrightarrow\operatorname{ann}_T(w)
\longrightarrow D_T/wD_T
\longrightarrow\ker(C/wC\longrightarrow T/wT)
\longrightarrow0
\]

となる。右端は三次元正則局所環上のtorsion-free加群だが、左端は非零の有限長加群である。特に$D_T/wD_T$自体はtorsion-freeではない。

この完全交叉Tでは

\[
\ell\operatorname{ann}_T(w)=\ell(T/wT)=sq.
\]

$C/wC$の局所第三Chern類は零であり、右端のtorsion-free核のそれは $-2sq$ となる。一方、左端の有限長torsionを含めたK理論の第三Chern補正は $+2sq$ で相殺する。従ってtorsionを捨てた核の負の値だけから、元の四次元加群の平滑化不能を推論してはならない。

### 偶数次元では有限長補正の交代和が相殺する

四次元では、有限長修正Tとその双対 $\operatorname{Ext}^4_R(T,R)$ は同じ長さを持つ。実際、$D_T^{**}=C^{**}$ であり、双対長完全列から

\[
\operatorname{Ext}^i_R(D_T,R)\simeq\operatorname{Ext}^i_R(C,R)\quad(i=1,2),
\qquad
\operatorname{Ext}^3_R(D_T,R)\simeq\operatorname{Ext}^4_R(T,R)
\]

を得る。自己双対複体の交代類に現れる

\[
[N^{**}/N]-[\operatorname{Ext}^1_R(N,R)]
+[\operatorname{Ext}^2_R(N,R)]-[\operatorname{Ext}^3_R(N,R)]
\]

について、$N=D_T$と$N=C$の**差**は

\[
[T]-[\operatorname{Ext}^4_R(T,R)]=0
\]

となる。ここで差は閉点に支持されるG0群、すなわち長さで測る群での等式である。各項自体には曲線に支持された部分があるため、個々の長さを有限と仮定しているわけではない。この相殺により、三次元で有効な整数の必要条件をそのまま移しても、今回の四次元の有限長補正は検出できない。

この限界は新しい平滑化を保証しない。残る商については、第一節の比較写像と中間微分の実際の変形を調べる必要がある。
