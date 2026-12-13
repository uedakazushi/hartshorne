# トーリック退化と局所自由性の障害

2026-12-13 / v0.3。主定理の証明は主原稿、局所自己Extと次の候補は主題別ノートを正本とする。

## 1. 既知の還元と今回の到達点

Tipler, *Stable toric sheaves. I: Chern classes*, [arXiv:2510.14651v3](https://arxiv.org/html/2510.14651v3), Proposition 2.6・Corollary 2.7 は、複素射影空間上のGieseker半安定束の存在を、同じChern多項式を持つsmoothableなGieseker半安定トーリックtorsion-free層の存在に還元する。Proposition 2.8 は階数2の半安定な問題をc1=0に還元する。非安定な束の問題は残る。定理番号はv3を用いる。

**今回証明した範囲。** Proposition 6.2の指定flag σk=〈ρ0,…,ρ_(k−1)〉で、最初の三つの幅が(1,b,c)、b,c≥1、最初の修正回数p3=p≥1の場合、構成される代表層は平滑化不能である。残りの幅や、指定flagに沿う余次元4以上の修正回数には制限を置かない。Theorems1.7–1.9の証明中の指定代表元が含まれる。これは同じChern多項式の全ての層、全てのトーリック商、別のflag構成の排除ではない。

証明は [主原稿](../papers/hartshorne.tex) の `thm:last-syzygy-height`、`cor:local-model-nonsmoothable`、`thm:tipler-flag-nonsmoothable` にある。独立点検済み。Chenの既知の最小例と同じsyzygyの機構であり、一般原理の新発見とはしない。Tiplerの全パラメータへの具体的適用の新規性は未確定。[文献ノート](literature.md) に一次資料・確認箇所を記す。

## 2. 局所模型と高さ障害

体K上のR=K[x,y,z]_(x,y,z)、b,c,p≥1について

\[
F=\operatorname{coker}(x,y^b,z^c)^t,\qquad
Q=R/(x,y,z^p),\qquad E=\ker(F\to Q)
\]

とし、商は第一生成元g0を1、残りを零へ送る。最小自由解消のBetti数は(4,3,1)、最終列は(x,−z^p,y)^tである。また

\[
E^{**}=F,\quad
\operatorname{Ext}^1_R(E,R)=R/(x,y^b,z^c),\quad
\operatorname{Ext}^2_R(E,R)=Q.
\]

完全な行列と証明は主原稿 `prop:toric-local-resolution` にある。三次元の特殊ファイバーを四次元の正則局所環Bへ平坦に持ち上げると、同じ階数の自由解消が持ち上がる。最終列の三成分のイデアルJについてExt²_B(M,B)=B/J。一般ファイバーが局所自由なら一様化元tの冪がJに入り、Jは高さ4になるが、三生成なので不可能である。実際にはB/Jは一次元完全交叉でtが非零因子となり、欠陥が平坦に残存する。

これは同変変形だけでなく全てのDVR変形を扱い、分岐も許す。B[1/t]とK((t))[[x,y,z]]を混同しない。後者への再完備化ではx=−tのような移動した特異点を落とし得る。

TiplerのUσ3=A³×(Gm)^(n−3)上では実際の指標がdeg(g0)=(-1,0,0)、deg(g1)=(0,-b,0)、deg(g2)=(0,0,-c)となる。第一Extの生成元指標は(0,0,0)、第二Extは(0,−1,−p)。余次元4以上の指定修正の台はこの開集合と交わらないため、上の模型を変えない。原稿はこの同定から平滑化不能を導いている。

計算用の補助次数はd=lcm(b,c)、deg(x,y,z)=(d,d/b,d/c)、deg(gi)=0である。この場合のExt生成元次数は−dと−(d+d/b+pd/c)。実トーラス指標や大域的twistとは区別する。

## 3. 局所自己Extと大域模型

[自己Extノート](local_self_ext.md) では全トーラス指標を保って完全列を証明し、

\[
\ell\operatorname{Ext}^1_R(E,E)=3bc+3p+\min(c,p),\qquad
\ell\operatorname{Ext}^2_R(E,E)=4p
\]

を得た。両Extに指標0はないが、非同変の一次変形は存在する。平滑化不能は一次方向の不在から導くのではなく、上の高さ障害による。証明と独立な厳密行列計算は19例の全指標で一致した。

[大域模型ノート](toric_global_models.md) §1では、三つの正の幅(1,b,c,0,…)の場合を飽和単項式イデアルJ_pの商の核として表示し、全K0類とChern characterを導出した。これは局所模型と高余次元修正の大域的な位置を示す。ただし既に平滑化不能と分かった層の大域自己Ext計算を、平滑化判定のために継続する必要はない。

## 4. 平方因子型の斉次化と余次元4の修正

Chen [arXiv:2606.25110v1](https://arxiv.org/pdf/2606.25110), Proposition3.1・3.5の局所平滑化可能な模型は、F=coker(x,y^b,z^(2a))の**第三生成元**からR/(x,y^b,z^a)へ射影する。商の長さはabで、第一生成元から長さabの商を取った排除済み模型と同じだが、Betti数は(5,4,1)となり、最終列の四成分が(x,y^b,z^a,t)へ変形する。

これをP^n上に置いたC=ker(F→O_Z(2a))、Z=V(x0,x1^b,x2^a)では

\[
c_3(C)=0,\qquad c_4(C)=5ab(a-b-1).
\]

b=2aの安定系列ではc4=−10a²(a+1)となり、n≥4でこの層をそのまま局所自由化することはできない。局所平滑化行列を斉次化した族も、n≥4では余次元4の反射層の特異性を残す。Ext層・Fittingイデアルの完全証明は主原稿 `thm:homogeneous-square-family` と `prop:square-codim-four-defect` にある。

余次元4のcycle class p4 H^4 の商でc4を消すにはp4=(5/3)a²(a+1)が必要である。a=2ではp4=20、a=3では60。実際の商を構成し、Tor2比較が非零なら高さ障害が再発することを証明した。長さ20の例の−5捩りはHM束と同じChern類(−1,4,0,0)を持つが非平滑化であり、全Giesekerモジュライの可約性を与える。これらの証明は主原稿第 `sec:square-modifications` 節、追加の局所情報と未判定の場合は [修正ノート](codimension_four_modifications.md) にある。

次はTor2比較が零のg0・g1からの商やcurvilinear商の局所変形を調べる。高さ障害がないことを平滑化可能性としない。Perrinの還元的極限の条件とChenの三次元の局所Chern類の適用範囲は [文献ノート](literature.md) で比較する。

主原稿のP2のghostから作るc3=12の反射層は別の構成であり、その障害を全ての大域化や全てのトーリック候補の障害とはしない。

## 負の自己拡大の次元による平滑化の必要条件

**位置づけ。** 以下は、主原稿 `thm:atiyah-negative-injection`（Luk–Yau の既知の接続原理の代数的帰結）と、導来 Hom の通常の半連続性を組み合わせた計算可能な判定である。新しい分解範囲を主張するものではない。指定flagの代表層は最終syzygyの高さにより既に排除済みであり、その一族について本条件を追加計算する優先度は低い。別の候補への補助判定として保持する。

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
