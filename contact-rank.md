# 从两条截面的接触到剩余不可约性与 Larsen 极大性

工作记录，条件性候选证明，未独立复核。下文把 SAC 的标量框架、算术秩估计及其解析输入整体列作假设。自守应用还需特征零不可约性输入。第 7 节是排除任意稀疏例外集的核心，第 9 节处理自守表示，第 10 节接回谱判据，第 11 节处理几何极大性。

## 1. 要证的秩命题

令 $\Gamma_D=\mathrm{Gal}(\overline{\mathbb Q}/D)$。设 $T_\ell$ 是 $\Gamma_{\mathbb Q}$ 的连续半单 $\mathbb Q_\ell$ 表示，维数 $n$ 固定，在固定有限集 $S$ 与 $\ell$ 外未分歧。允许一开始略去有限个系数素数。假设对 $p\notin S$、 $p\ne\ell$ 和 $a\ge1$，算术 Frobenius 满足

$$
c(p,a)=\mathrm{tr}\ T_\ell(\mathrm{Frob}_ p^a)\in\mathbb Z,\qquad
|c(p,a)|\le C(p^a)^C,
$$

且整数与 $\ell$ 无关。取稳定格，令 $t_\ell$ 为迹， $\bar t_\ell$ 为其约化。定义

$$
r_\ell=\mathrm{rank}_ {\mathbb Q_\ell}
     (t_\ell(g^{-1}h))_ {h,g\in\Gamma_{\mathbb Q}},\quad
d_\ell=\mathrm{rank}_ {\mathbb F_\ell}
     (\bar t_\ell(g^{-1}h))_ {h,g\in\Gamma_{\mathbb Q}},\quad
r=\max_\ell r_\ell.
$$

无限表的秩取有限子式的最大秩。**目标等式**为对每个充分大的 $\ell$，

$$
                 d_\ell=r_\ell=r. \qquad (1)
$$

这是用逐素数 Frobenius 谱的幂和作输入。没有假设任意两个 Galois 元素之积的迹跨特征相容。难点正是从共轭类上的公共数据得到整张平移表的秩下界。

特征零矩阵代数由群像线性张成。扩到代数闭包后，按互不同构的简单成分 $W_v$，它是 $\prod_v\mathrm{End}(W_v)$，迹配对在各因子上带非零的重数权，故 $r_\ell=\sum_v(\dim W_v)^2\le n^2$。剩余迹只看半单化，故

$$
d_\ell\le \sum_{U\ \mathrm{distinct}}(\dim U)^2
    \le \sum_v(\dim W_v)^2.
$$

第二个不等式可对每个 $W_v$ 取稳定格，先列出它的全部剩余合成因子，再去掉重叠项。若某个 $W_v$ 分裂，平方和严格变小。若两个不同成分合并，去重也给出严格不等式。因此 (1) 会同时保证每个绝对简单成分约化仍简单、不同成分仍不同，且两种特征下半单化的交换子代数等维。这里用剩余半单化与稳定格选择无关。下设 $r>0$。

## 2. 依赖的 SAC 输入

引用 [SAC I](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex) 和 [SAC II](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026/build/main.tex) 的定理名称及源码标签。下述是需要使用的具体强度。

* I 的定义 6.3、引理 6.4、定义 11.7、定理 12.3、正则截面与交引理（int:regular-list），以及 II 的 Integral projectives for scalar cohomology（int:weak）。在两轴上使用同一个整系数投射对象框架 $R$。每个固定有限 Galois 层上可用受控族，升层保持旧图。有效增量在 $H^0$ 上单射。互不相交的光滑紧支撑边给出接触，双截面 $K_{P,Q}R(D)$ 集中在零次，任意扭转均可。单个边与端点单轴截面也有此性质。接触两条件的消失子对象之交等于沿它们之和消失的子对象。
* I 的 Synthetic Riemann–Roch for a star（int:spectral）和惯性界。按 II 的参考宽度 $b_0$，模 $m$ 的长度记为 $|Y|_ m=b_0^2\ \mathrm{length}(Y)/\log m$，有理秩也乘 $b_0^2$。矩形宽度 $(w_1,w_2)$ 为正时截面长度为 $w_1w_2$。任意两轴扭转的归一化 Euler 示性数为 $w_1w_2-\mathcal E(P)$，其中宽度含带符号边的质量， $P$ 为带符号边。一个宽度为零时只剩 $H^1$，一个宽度非负时 $H^2=0$。能量采用 I 的定义 5.4 和推论 5.5，包含其 Artin 零点输入。
* II 的 Rank from reduction（ad:logrings）、Uniform loss under reduction（tate:matrixloss）。若 $A$ 是参数 $u$ 的同一受控整投射对象族之间的 tame 箭头，则对所有 $m>1$ 有

$$
0\le \mathrm{rk}(A)-|\mathrm{im}\ A_m|_ m
 \le \frac{P(u)\mathrm{rk}(A)+3b_0^2 e^{-u}}{\log m}, \qquad (2)
$$

其中多项式与族有关。对象自身的归一化长度在每个模数等于其秩。格无挠，故模 $q^k$ 上乘 $q^j$ 的核长是对象长度的 $\min(j,k)/k$ 倍，直接用相邻幂的过滤即可。

全文的长度、交、像和核均在相应实现的阿贝尔范畴中计算。写成变量满足若干方程的地方指相应核或拉回。不会由长度小推断对象为零，也不要求短正合列在模 $\ell$ 的实现里分裂。

## 3. 选取一个固定层

选 $r_q=r$，取见证子式 $B=(t_q(g_i^{-1}h_j))_ {j,i=1}^r$，令 $\beta=v_q(\det B)$。固定整数 $k>4\beta$。取 $T_q\bmod q^k$ 的核域，再合成一个与它线性无交的素数分圆域 $\mathbb Q(\zeta_s)$， $s\ge5$ 可取在前者未分歧，因全分歧而线性无交。记合成域为 $K$， $G=\mathrm{Gal}(K/\mathbb Q)$。重新选取 $g_i,h_j$ 的提升，使前者分圆坐标均为 $1$，后者均为某个固定 $c\ne\pm1$。以下仍用同样字母记其在 $G$ 中的像， $B$ 的模 $q^k$ 值不变。

令 $L=\log\ell$， $H=L^3$。选固定小常数 $0<\delta<(\log2)/3$ 和

$$
8\log L\le\log X\le 8\log L+1,\qquad u=1+\log X,
$$

使 $[\log X-\delta,\log X+\delta]$ 避开所有 $p\in S\cup\lbrace q\rbrace \cup\mathrm{Ram}(K)$ 的正整数倍 $a\log p$。单位区间扩大两端 $\delta$ 后，每个坏素数只有有界多个禁点，先取 $\delta$ 充分小即可。记 $\mathcal P$ 为窗口中出现的有理素数底数。对每个 $p$，幂次 $a(p)$ 至多一个，且 $p\le e^\delta X<\ell$。保留高次素幂，权取整数 $c_p=c(p,a(p))$。

取光滑非负函数 $f$，紧支撑在 $(0,\delta)$，积分一。两轴矩形 $D$ 宽度 $(1,H)$，每轴取固定有理位置上方的等时长标记，记 $V=H^0R(D)$。用归一化 Haar 测度，令

$$
P_i(t,g)=|G|\ \mathbf{1}_ {g=g_i} f(t),\qquad
Q_j(t,g)=|G|\ \mathbf{1}_ {g=h_j} H e^{-t} f(t-\log X).
$$

对边 $P$ 记 $\mu P=\int P$， $\nu P=\int e^tP$。有

$$
\mu P_i=1,\quad \nu P_i=O(1),\qquad
\nu Q_j=H,\quad \mu Q_j=O(H/X).
$$

固定层上能量 $\mathcal E(P_i)=O(1)$， $\mathcal E(Q_j)=O(H^2/X)$，因为平移只给平衡函数的 Fourier 变换乘相位及此处的幅度 $H/\sqrt X$。下文常数可依赖 $q,k,K,f,r$。这些参数在令 $\ell$ 趋于无穷前已固定。

## 4. 固定层的两个引理

### 4.1. 接触限制几乎不损失输入长度

写 $P=P_i,\ Q=Q_j$， $C_{ji}(D)=H^0 K_{P,Q}R(D)$，令 $\pi_{ji}:V\to C_{ji}(D)$ 为限制。对所有模数有

$$
       |\ker\pi_{ji}|_ m\le H\mu Q+\mathcal E(P+Q)
                   \ll 1+H^2/X. \qquad (3)
$$

取第一轴固定有理位置上方质量 $\mu Q$ 的等时长单轴增量 $U$，置 $D'=D+U$。则 $D'-P-Q$ 的第一宽度为零， $D'-Q$ 的第二宽度为零，且 $D-P$ 的第一宽度也为零。因此

$$
|H^1R(D'-P-Q)|_ m=\mathcal E(P+Q),\qquad
H^0R(D'-Q)=H^0R(D-P)=0.
$$

在 $H^0R(D')$ 中， $H^0R(D'-P)$ 与 $H^0R(D)$ 的交为 $H^0R(D-P)=0$，由边与单轴条件的接触正则性得到。所以 $|H^0R(D'-P)|_ m\le H\mu Q$。

令 $J$ 为 $R(D'-P-Q)\to R(D'-P)\oplus R(D'-Q)$ 的锥。由双截面的定义， $H^0R(D')\to C_{ji}(D')$ 的核为 $H^0J$ 的像。锥长正合列给出 $|H^0J|_ m\le H\mu Q+\mathcal E(P+Q)$。用 $V\hookrightarrow H^0R(D')$ 和限制方块的交换性即得 (3)。特别地，没有对两个宽度同时为负的扭转假设任何额外消失。

### 4.2. 按底素数分解接触

第二轴上仅需在 $\mathcal P$ 中设置守卫（guard）。在无穷处，两个标号若能把同一位置送到同一位置，其商落在分解群，在额外分圆坐标只能为 $\pm1$。这被 $c$ 的选择排除。有限处的局部代价只比较同轨道的标号。若在 $w\mid p$ 有跨边比较，则时间差为 $a(p)\log p$，且

$$
                     g_i^{-1}h_j=\mathrm{Frob}_ w^{a(p)} \quad\text{在 }G\text{ 中}. \qquad (4)
$$

这里各 $p$ 在 $K$ 未分歧。用 I 的局部代价上界，取第二轴整组增量 $A=\sum_{p\in\mathcal P} A_p$， $A_p$ 在 $p$ 上所有位置具有相同的充分大时长。各时长至多 $X^{O(1)}$，可同时覆盖所有 $i,j$，亦覆盖其升层后的子条件。由守卫性质 $C(D-A)\to C(D)$ 为零，对所有扭转成立，下略去 $j,i$。

对第二轴支撑不交的 $B_1,B_2$，单轴中国剩余规则施加 $K_{P,Q}$ 后仍成立。四角的接触均集中在零次，故有短正合列

$$
0\to C(D-B_1-B_2)\to C(D-B_1)\oplus C(D-B_2)
\to C(D)\to0.
$$

不需要在整系数层构造任何局部直和分解。令 $B_p=A-A_p$，直接用扭转增加

$$
 \alpha_{ji,p}: C_{ji}(D)\longrightarrow C_{ji}(D+B_p).
$$

这些箭头满足下列三条性质。

1. 对固定 $j,i$，所有 $\alpha_{ji,p}$ 联合为单射。事实上对任何不交的 $B_1,B_2$，平移上述短正合列得 $C(D)\hookrightarrow C(D+B_1)\oplus C(D+B_2)$。把整组位置分为两组，分别增加其中一组，再对尚未增加的那组递归应用，直到只剩一个位置未增加。一元时箭头为恒等。空集时零增量是守卫，故 $C(D)=0$。
2. 若在 $p$ 没有跨边比较， $B_p$ 已是守卫，故 $\alpha_{ji,p}=0$。无论是否为零，其像均被继续增加 $A_p$ 杀死，因为总增量为 $A$。两条性质也适用于升层后的任何子条件，且限制与增量交换。
3. 在固定层上， $\pi_{ji}$ 和 $\alpha_{ji,p}$ 都由整投射对象的 tame 箭头给出。按 I 的 Recovery of restriction diagrams（int:recovery）与 II 的 Common matrices for coefficient changes（int:coeffchange），用有限 Čech 复形实现扭转和限制。接触在每个加性实现中集中于零次，故在投射对象族中可消去其他次数。在顶端用协变 Hom，底端用取值于反范畴的逆变 Hom，逐项分裂可消项，见 II 的 TR:coords 前一段和 I 的分裂振幅引理。取 $p$ 为族的附加索引，每个目标只需一次扭转增加。性质 1 的归纳只用于证明给定实现中一个核为零，未在整系数族中串行复合 $|\mathcal P|$ 个矩阵。

最后一点中的控制可直接核对。所有时间支撑为 $O(u)$，固定层标号数为常数，边及各阶加权导数为 $\exp(O_j(u))$。不交边的分离和扭转的 allowance 可按 I 定义 11.2 后的构造在 $O(u)$ 平移尺度上取得。标记（pin）底素数、时长和总质量均为 $\exp(O(u))$，宽度也满足此界。只须固定个数的 Čech 方向和有界复形长度。因而 II 的受控族假设适用。

## 5. 用一个整矩阵转移秩下界

定义

$$
\mathcal A: V^r\oplus V^{r^2}\longrightarrow
          \bigoplus_{j,i,p} C_{ji}(D+B_p)\oplus V^r,
$$

$$
\mathcal A(x,y)=
\left( \big(\alpha_{ji,p}\pi_{ji}(y_{ji}-c_p x_i)\big)_ {j,i,p},\quad
                 \left(\sum_i y_{ji}\right)_ j \right). \qquad (5)
$$

引入 $y_{ji}$ 是为了只在同一个 $V$ 中求和。不同接触对象之间没有预设的同构。按 I 的 log ring 矩阵规则，此族 tame。确实有 $|\mathcal P|$ 和 $|c_p|$ 至多 $\exp(O(u))$，可按整数绝对值重复各项并赋予符号，以有界次块矩阵乘法完成所有求和。虽然输出项数随 $X$ 增长，(2) 中的像秩仍由源的秩 $(r+r^2)H$ 控制。

模 $q^k$ 时，若 $\alpha_{ji,p}$ 非零，(4) 与相容性给出 $c_p\equiv B_{ji}\pmod{q^k}$。若箭头为零，替换系数也不改变该行。用第 4.2 节的联合单射，核中 $w_{ji}=y_{ji}-B_{ji}x_i$ 属于 $\ker\pi_{ji}$，而令所有 $w_{ji}=0$ 后只余 $Bx=0$。Smith 标准形中各指数之和为 $\beta<k$。用 (3) 得

$$
|\ker\mathcal A_{q^k}|_ {q^k}
   \le \frac{\beta}{k}H+O_r(1+H^2/X).
$$

应用 (2) 的左边于 $q^k$，右边于 $\ell$，两个模数的源长度相同。因此

$$
|\ker\mathcal A_\ell|_ \ell
 \le |\ker\mathcal A_{q^k}|_ {q^k}
       +\frac{P(u)(r+r^2)H+3b_0^2 e^{-u}}{\log\ell}
 \le (\beta/k+o(1))H. \qquad (6)
$$

关键在于 $u=O(1+\log\log\ell)$，而 $P$ 对这一整个族固定。到 (6) 为止都没有把层换成剩余表示的核域。

## 6. 模 $\ell$ 后的细分

本节在模 $\ell$ 的实现内逐个 $\ell$ 工作。取 $K'$ 为 $K$ 与稳定格模 $\ell$ 表示核域的合成域， $G'=\mathrm{Gal}(K'/\mathbb Q)$， $m'=[K':\mathbb Q]$。有 $m'\le |G|\ell^{n^2}$，仅固定有限集和 $\ell$ 可以分歧。局部不同指数的界 $e-1+e\ v_p(e)$ 给出

$$
  \frac{\log|\mathrm{disc}\ K'|}{m'}
  \le\sum_{p\ \mathrm{ramified}}(1+v_p(e_p))\log p=O(\log\ell).
$$

这里 $e_p$ 为分歧指数。该不同指数界可在最大未分歧子扩张上微分一致化元的 Eisenstein 多项式得到，各非零导数项的赋值模 $e$ 不同。所有 $p\in\mathcal P$ 在 $K'$ 中仍未分歧。

把 $P_i$ 按 $g\in G'$ 在 $g_i$ 上的所有提升拆为 $P_{ig}$，各块保持原厚度。同样分解 $Q_j$ 为 $Q_{jh}$。不改变矩形、原来的两条边和 (5) 的所有箭头。只在这个单独的实现中使用细层的新限制。这里固定 II 的 The simultaneous system of rectangular sections 所用的同一套一轴数据。按 I 定理 12.3 的升层相容性，在更高层重算旧图，与原图同构，且相容于所有旧限制和扭转增量。

### 6.1. 每一侧的总余核长度

对单块 $A$ 记 $Z(A)=H^0 R(D-A)\subseteq V$， $V(A)=V/Z(A)$。有单射

$$
a_i:V\longrightarrow \bigoplus_{g\mapsto g_i} V(P_{ig}),
\qquad b_j:V\longrightarrow \bigoplus_{h\mapsto h_j} V(Q_{jh}).
$$

因为同侧的任一组块和另一个不同块互不相交，迭代接触的交公式，左图的核为 $Z(P_i)=0$，右图同理。每个块的两种质量不超过总质量， $D-A$ 宽度非负。用 $H^2=0$ 和 Riemann–Roch 得

$$
|V(A)|_ \ell\le H\mu A+(1-\mu A)\nu A+\mathcal E(A).
$$

用 I 的 Uniform zero count（int:count）可以直接估计右端最后一项。令 $B_A=1$ 或 $H/\sqrt X$，分别用于源和靶。平衡函数在单一标号的时间 Fourier 变换绝对值为 $O_f(B_A(1+|\tau|)^{-2})$，常数可含固定的 $|G|$。不可约表示 $\sigma$ 的矩阵平方范数还要乘 $\dim\sigma/(m')^2$。在单位区间上，按 $\dim\sigma$ 加权的零点数为 $O(\log|\mathrm{disc}\ K'|+m'\log(2+|\tau|))$。求和得到

$$
 \mathcal E(A)\ll \frac{B_A^2}{m'}(1+\log\ell).
$$

每侧最多 $m'$ 块，故

$$
\epsilon_i=|\mathrm{coker}\ a_i|_ \ell\ll 1+\log\ell=o(H),
\qquad
\eta_j=|\mathrm{coker}\ b_j|_ \ell\ll
                 (H^2/X)(1+\log\ell)=o(H). \qquad (7)
$$

这一步只用单块能量上界。没有把高层上的 tame 常数当作一致常数。

### 6.2. 接触的细分能检测原分量

对 $p\in\mathcal P$，定义 $C_{ji,p}(D)=\mathrm{im}\ \alpha_{ji,p}\subseteq C_{ji}(D+B_p)$。限制给出单射

$$
 C_{ji,p}(D)\ \longrightarrow
 \bigoplus_{g\mapsto g_i,\ h\mapsto h_j}
 H^0 K_{P_{ig},Q_{jh}}R(D)_ p. \qquad (8)
$$

右侧下标同样指从 $D$ 增加 $B_p$ 后的像。证明只需把一侧二分为 $A_1,A_2$，另一侧记作 $Q$，再迭代。 $A_1,A_2$ 的标号不交，时间落在长度小于 $\log2$ 的同一窗口。它们在 $p$ 的接触代价是零，因时间差只能为零而惯性群平凡。取第二轴上离开 $p$ 的增量 $B'$ 作为这两块相互接触的守卫，可包含无穷处。这里只需逐层存在性。

由交公式，商层有短正合列

$$
0\to\mathcal O/(A_1+A_2)
  \to\mathcal O/A_1\oplus\mathcal O/A_2
  \to\mathcal O/(A_1,A_2)\to0.
$$

各项表示按相应消失条件取商。用 I 的正则性引理在所有扭转处取导出截面，再施加 $K_Q$，得到三角

$$
 K_{A_1+A_2,Q}R
 \to K_{A_1,Q}R\oplus K_{A_2,Q}R
 \to K_Q K_{A_1,A_2}R
 \to K_{A_1+A_2,Q}R[1].
$$

在扭转 $D+B_p$ 处，因 $K_{A_1,A_2}$ 只在零次有上同调，第三项的 $H^{-1}$ 自然嵌入 $H^0 K_{A_1,A_2}R(D+B_p-Q)$。故增加 $B'$ 杀死这个 $H^{-1}$，也杀死第一箭头的 $H^0$ 核。另一方面，第 4.2 节表明 $\mathrm{im}\ \alpha_{ji,p}$ 被继续增加 $A_p$ 杀死。因 $B'$ 与 $A_p$ 不交，两次增加的联合箭头在 $C_{ji}(D+B_p)$ 上为单射，故该像与前述核的交为零。此论证对中间每一对子条件成立。先细分源，再细分靶便得 (8)。这个论证没有把三个条件误当作正则列。

按第 4.2 节局部代价，右边可能非零的项必满足

$$
              g^{-1}h=\mathrm{Frob}_ {w'}^{a(p)}
                       \quad\text{在 }G'\text{ 中},\quad w'\mid p.
$$

因此在该项上 $c_p\bmod\ell=\bar t_\ell(g^{-1}h)$。没有要求每一个细标号对都由窗口中的素数击中。

## 7. 逐素数矛盾

令 $d=d_\ell$。迹表经过 $G'$，在 $\mathbb F_\ell$ 上作秩分解

$$
\bar t_\ell(g^{-1}h)=\sum_{\alpha=1}^d u_\alpha(h)v_\alpha(g).
$$

对 (5) 构造下列核的子对象，所有变量均在模 $\ell$ 的实现中。

**第一步**　从 $x\in V^r$ 出发。对每个 $i,\alpha$ 要求存在 $z_{i\alpha}\in V$，使

$$
z_{i\alpha}-v_\alpha(g)x_i\in Z(P_{ig})
              \qquad\text{对所有 }g\mapsto g_i.
$$

这正是 $\mathrm{diag}(v_\alpha(g))a_i(x_i)$ 在 $\mathrm{im}\ a_i$ 中。故每次损失的长度至多 $\epsilon_i$，存在时解唯一。形式上先取到 $\mathrm{coker}\ a_i$ 的复合之核，再用单态 $a_i$ 到其像的逆。

**第二步**　对每个 $\alpha$ 施加 $\sum_i z_{i\alpha}=0$，总损失至多 $dH$。

**第三步**　对每个 $j,i$ 要求存在唯一的 $y_{ji}\in V$ 使

$$
 y_{ji}-\sum_\alpha u_\alpha(h)z_{i\alpha}\in Z(Q_{jh})
                      \qquad\text{对所有 }h\mapsto h_j.
$$

同样每次代价至多 $\eta_j$。第二步与 $b_j$ 的单射性保证 $\sum_i y_{ji}=0$。

在 (8) 右端的任一非零项，沿源或靶消失的截面都限制为零。确实，双截面的自然限制与任一入射的单条件消失映射的复合零伦，再增加 $B_p$ 仍为零。因此 $y_{ji}$ 与 $c_p x_i$ 在该项的限制相等。由 (8) 在原来整个 $p$ 分量也相等，再对所有 $p$ 分别应用即得 (5) 的第一组方程。构造以 $x$ 为首坐标，故得到核的子对象，且

$$
|\ker\mathcal A_\ell|_ \ell
 \ge (r-d)H-d\sum_i\epsilon_i-r\sum_j\eta_j
 = (r-d)H-o(H). \qquad (9)
$$

用 (6) 和 (9)，对每个充分大的 $\ell$ 有 $0\le r-d_\ell\le\beta/k+o(1)<1$。这是整数，故 (1) 成立。即使假设例外素数增长任意快，同样的 $q,k,K$ 和同一个多项式 $P$ 也适用于其中每一个。

## 8. 从有理数域到任意数域

设 $F$ 为数域。把第 1 节的群换成 $\Gamma_F$，假设好处的幂迹 $c(v,j)$ 是公共整数，大小至多 $C((Nv)^j)^C$，除去固定有限集及系数特征的所有位置。此时 (1) 仍成立。具体改动如下。

* 在 $\Gamma_F$ 中选择子式。 $K/\mathbb Q$ 取包含 $F$ 和模 $q^k$ 核域的正规闭包，再添加辅助分圆坐标。所有行列标号均固定 $F$。细层 $K'$ 也取正规闭包，包含模 $\ell$ 的核域。因为 $\Gamma_F$ 的指数固定，至多取 $[F:\mathbb Q]$ 个共轭核域的合成，故 $m'\le C\ell^{C}$。分歧集仍只多 $\ell$，判别式估计不变。
* 在固定层 $K$ 上，对每个 $p\in\mathcal P$ 再按 $w\mid p$ 分割第二轴的标记。I 定义 6.1 的局部图以第二轴位置 $w$ 为基点，不同位置的标记不交，故第 4 节逐个 $w$ 给出箭头 $\alpha_{ji,w}$。令 $v=w|_ F$， $f_v=[k_v:\mathbb F_p]$。若 $f_v\nmid a(p)$，置 $c_w=0$。若 $f_v\mid a(p)$，取

$$
 c_w=c(v,a(p)/f_v).
$$

在 (5) 中按 $w$ 分别列方程。若 $w$ 分量可能非零，则 (4) 右端固定 $F$。未分歧分解群在 $k_w$ 上由 $p$ 次幂映射生成，固定 $F_v$ 的子群由其 $f_v$ 次幂生成。这给出 $f_v\mid a(p)$，且迹正好是上述 $c_w$。此论证不需要 $F/\mathbb Q$ 正规。

* 升层后， $w$ 表示所有 $w'\mid w$ 的集合。(8) 的守卫离开整个集合，因为其中均未分歧。任一可能非零细分量都来自某个 $w'\mid w$，其在 $F$ 的下方仍是 $v$。所以两边使用同一整数。每个 $p$ 的固定层位置数有界，所有估计不变。

**只需交换子代数等维时的另一种下降。** 也可对 $I_\ell=\mathrm{Ind}_ {\Gamma_F}^{\Gamma_{\mathbb Q}}T_\ell$ 用第 1–7 节。Frobenius 的每个长度 $f_v$ 的循环对第 $a$ 次幂的迹贡献为 $f_v c(v,a/f_v)$ 或零，视 $f_v\mid a$ 与否。特征零诱导半单，剩余半单表示的诱导在 $\ell$ 不整除正规闭包次数时也半单。确实，限制到正规核后由 Clifford 理论半单，再对有限商平均投影即可。诱导正合，因此剩余诱导的半单化等于半单化的诱导。

按 Mackey 分解， $\mathrm{End}(I_\ell)$ 的维数为各双陪集给出的 Hom 维数之和。每个 Hom 维数在剩余半单化后只增不减。先取饱和的整 Hom 格并约化，再把两个参数都半单化，后一不等式由沿合成列的左正合性得到。交群可以换到共同正规核再平均，因而这里限制与半单化相容。总和由 (1) 不变，故恒等双陪集那一项不变，即

$$
 \dim_{\mathbb Q_\ell}\mathrm{End}_ {\Gamma_F}(T_\ell)
 = \dim_{\mathbb F_\ell}\mathrm{End}_ {\Gamma_F}(\bar T_\ell^{\mathrm{ss}}).
 \qquad (10)
$$

这条替代论证只给 (10) 及每个 $\ell$ 内部的成分保持，不用它断言跨素数的最大秩相等。

## 9. 自守应用

设 $F$ 全实或 CM， $\pi$ 是 $\mathrm{GL}_ n(\mathbb A_F)$ 上任意秩的正则代数、可极化尖点自守表示。使用 [OpenAI VII 的 Polarized cuspidal representations](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/build/main.tex#L6902-L6993) 所声称的特征零绝对不可约性。这里实际上只需在所有充分大系数处成立。按该定理证明中的归一化，取共同 Tate 扭转使所有好处几何 Frobenius 根整，再对偶改用算术 Frobenius。整性用到固定的 Hodge–Tate 权和好处 crystalline 比较，纯性给出幂迹所需的复绝对值界。

记所得相容系为 $V_\lambda$，在固定数域 $E$ 的各完备化上实现。施行限制标量

$$
 T_\ell=\bigoplus_{\lambda\mid\ell}
               \mathrm{Res}_ {E_\lambda/\mathbb Q_\ell}V_\lambda .
$$

其好处幂迹是原幂迹的数域迹，故满足第 8 节假设。扩到 $\overline{\mathbb Q}_ \ell$ 后每个嵌入对应的 $V_\lambda$ 均作为绝对简单成分出现。由 (1) 每个成分的约化都保持简单。这同时处理所有 $\lambda\mid\ell$，没有剩余次数为一的要求。对偶与扭转不改变不可约性。

还可以限制到 $F(\zeta_\ell)$。记所得原始剩余绝对不可约表示为 $W$。若限制可约，则因子群正规，限制半单，交换子代数维数大于一。循环群 $\mathrm{Gal}(F(\zeta_\ell)/F)$ 的阶与 $\ell$ 互素，在该代数上的不变量只有标量，故有非平凡自扭转 $W\simeq W\otimes\eta$，取行列式知其阶 $d$ 整除 $n$。充分大的 $\ell$ 在 $F$ 未分歧，惯性群满射到该循环群。用 [Hui 定理 4.1 的温惯性权界](https://arxiv.org/pdf/2208.04002#page=29)，公共扭转后，各惯性特征的基本特征指数的 $\ell$ 进数字均在 $[0,C]$。升到共同级别 $h$ 只重复数字，故指数除以 $\ell^h-1$ 后都在 $\mathbb R/\mathbb Z$ 长度至多 $C/(\ell-1)$ 的同一弧上。 $\eta$ 平移的圆周距离至少 $1/d\ge1/n$，不可能保持此多重集。故对每个充分大的 $\ell$ 及所有 $\lambda\mid\ell$，

$$
   \bar\rho_{\pi,\lambda}^{\mathrm{ss}}|_ {\Gamma_{F(\zeta_\ell)}}
              \quad\text{绝对不可约}. \qquad (11)
$$

上述结论没有处理无极化自守表示的一般构造或特征零不可约性。第 8 节的成分保持本身不要求极化。

## 10. 回到逐素数的谱判据

现在用同一论证排除剩余包络的维数下降。以下也提供第 11 节所需的特征零维数比较。

令 $W$ 为连通约化群 $J$ 的忠实表示，维数有界，极大环面在 $W$ 上的权在某组基下有界。考虑矩阵坐标在 $J$ 上次数不超过 $a$ 的多项式限制空间，维数记为 $h_J(a)$。对 $a\ge1$ 有一致的界

$$
 \binom{a+\dim J}{\dim J}\ \le\ h_J(a)
                     \le C(1+a)^{\dim J}. \qquad (12)
$$

下界由矩阵元中选取超越基得到。在大胞腔 $U^-TU^+$ 上取所有根子群的参数与环面参数。对根 $\alpha$，根子群在从权 $\chi$ 到权 $\psi$ 的块内，参数的 $j$ 次项只能在 $\psi-\chi=j\alpha$ 时出现，这是环面共轭给出的恒等式，对正特征仍成立。由于权差有界， $\alpha$ 是非零整向量， $j$ 一致有界。大胞腔上矩阵元在根参数为多项式、在环面参数为 Laurent 多项式，各指数绝对值一致有界。次数 $a$ 的乘积的指数至多线性增长，数出单项式给出上界。大胞腔稠密，限制无核。

设 $T_\ell$ 为第 8 节的有理系，允许先作固定有限扩张使特征零单值群 $G_\ell$ 连通。假设特征零形式特征有界，通常由 [Serre 的结论，见 Hui 定理 2.4](https://arxiv.org/pdf/2208.04002#page=9)。对每个固定的 $a$ 用 (1) 于

$$
                       T_\ell[a]=(\mathbf{1}\oplus T_\ell)^{\otimes a}.
$$

这是半单表示，因为特征零 Zariski 闭包约化。幂迹变为 $(1+c(v,j))^a$。特征零平移表的秩等于 $h_{G_\ell}(a)$，因为张量表示的矩阵元张成所有次数不超过 $a$ 的单项式，且群像稠密，矩阵系数空间的维数就是群像线性张成的维数。

取 $D_0=\max_\ell\dim G_\ell$，固定一个充分大的 $a$ 使
$\binom{a+D_0}{D_0}>C(1+a)^{D_0-1}$，其中 $C$ 同时覆盖下文两种形式特征。 $D_0=0$ 时无需比较。由 (1)，对所有充分大的 $\ell$，剩余平移表的秩至少 $\binom{a+D_0}{D_0}$，特征零秩也如此。由 (12) 先得到 $\dim G_\ell=D_0$。这里先固定 $a$ 再取大素数，不交换两个极限。

若剩余半单像落在有界形式特征的连通约化包络 $H_\ell$ 中，同一剩余平移表的秩至多 $h_{H_\ell}(a)$。这是因为可在 $\mathbf{1}\oplus\bar T_\ell^{\mathrm{ss}}$ 上取张量幂计算剩余迹，群像的矩阵元空间维数是上界，无需该张量幂半单。因此 (12) 迫使 $\dim H_\ell\ge D_0$。

对[原逐素数判据](square-root-bound.md)的两类系，用 [Hui 定理 2.11、3.1、4.1](https://arxiv.org/pdf/2208.04002#page=12) 给出的固定有限扩张和包络。由 [Hui 命题 3.5、3.7](https://arxiv.org/pdf/2208.04002#page=17)，在有限系数扩张上的约化模型特殊纤维中有一子群，其表示半单化的像为 $H_\ell$。故 $\dim H_\ell\le\dim G_\ell$。两式合并得

$$
 \dim H_\ell=\dim G_\ell,\qquad
 \frac{\dim H_\ell+\mathrm{rank}\  H_\ell}{2}
       =\frac{D_0+\mathrm{rank}\ G_\ell}{2}=s_0 .
$$

于是若采用原记录第 6 节中在有效 Chebotarev 输入下的谱识别式 $D_\ell(A)=s(H_\ell)$，就得到所求 $D_\ell(A)=s_0$。本次两项主要应用都可以直接使用 (1) 和 (10)，不依赖原记录的谱识别式和双素数平均估计。

## 11. Larsen 极大性

采用 [Hui–Larsen 猜想 1.1](https://arxiv.org/pdf/1707.07366#page=4) 的约定。对光滑固有簇 $Y/F$ 的第 $i$ 次几何 étale 上同调，记像为 $\Gamma_\ell$，Zariski 闭包为 $\mathcal G_\ell$。将 $\Gamma_\ell\cap\mathcal G_\ell^\circ$ 投到 $\mathcal G_\ell^\circ/\mathrm{Rad}(\mathcal G_\ell^\circ)$，再在其单连通覆盖的 $\mathbb Q_\ell$ 点中取全逆像，记为 $\Gamma_\ell^{\mathrm{sc}}$。结论是对所有充分大的 $\ell$，此逆像为超特殊极大紧子群。

### 11.1. 数域

取固定有限扩张使 $\mathcal G_\ell$ 连通。可用 [Hui–Larsen 第 3 页](https://arxiv.org/pdf/1707.07366#page=3) 的连通化结论。对

$$
 T_\ell=\left(H^i_{\mathrm{\acute et}}
       (Y_{\overline F},\mathbb Q_\ell)^\vee\right)^{\mathrm{ss}}
$$

使用 (10)。光滑固有基变换和 Weil 猜想给出共同整多项式与幂迹界，对偶用于算术 Frobenius 约定。特征零半单化后约化再半单化，与原表示约化再半单化相同，可取沿合成列饱和的格逐层比较。对偶不改变交换子代数维数。这正给出 [Hui–Larsen 定理 1.2 的条件 (∗)](https://arxiv.org/pdf/1707.07366#page=5)，故得极大性和约化商未分歧。回到原域，有限扩张不改变单位分支。原群的相应逆像紧且包含已经极大的紧子群，故相等。紧性也可由单连通覆盖为有限态射得到。

### 11.2. 有限生成的特征零域

这里需注意原猜想容许 $F\subset\mathbb C$ 为有限生成域。以下不假设一般上同调在特征零半单。把 $Y$ 展开为数域上光滑几何整基底 $S$ 上的光滑固有族，缩小基底后对所有 $\ell$ 有相应的 lisse 上同调层。任一闭点 $s$ 的像经选取道路嵌入泛点的像，记其代数闭包为 $\mathcal H_{\ell,s}\subseteq\mathcal G_\ell$。对代数群 $J$ 记 $J^{\mathrm{red}}=J^\circ/R_u(J^\circ)$。

令 $D_*=\max_\ell\dim\mathcal G_\ell^{\mathrm{red}}$，选达到最大值的素数 $q$。存在一个闭点 $s$ 使 $\Gamma_{q,s}=\Gamma_q$。说明如下。紧 $q$ 进线性群 $\Gamma_q$ 有开正规有限生成 $\mathrm{pro}\text{-}q$ 子群 $U$，其 Frattini 子群 $\Phi(U)$ 在 $\Gamma_q$ 中开正规。对有限商 $\Gamma_q/\Phi(U)$ 对应的连通有限 étale 覆盖用 Hilbert 不可约定理取闭点使该商仍满，参见[固定素数的特化论证](https://arxiv.org/pdf/2602.19835#page=11)。具体可经缩小和 Noether 正规化投到仿射空间，在复合覆盖上取连通纤维。闭点像与 $U$ 的交满射到 $U/\Phi(U)$，故包含 $U$，从而等于 $\Gamma_q$。

对这一固定数域闭纤维，取一次固定有限扩张使其单值群连通，用第 10 节的特征零部分。原表示在半单化上的单位分支像即其连通约化商，故对所有充分大的 $\ell$，

$$
 \dim\mathcal H_{\ell,s}^{\mathrm{red}}
 \ge \dim\mathcal H_{q,s}^{\mathrm{red}}=D_*.
$$

这里也可改用 [OpenAI VII 的 Connected monodromy and the abelian part](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/build/main.tex#L7316-L7325) 对该数域闭纤维的比较结论。

反过来，在特征零取 $\mathcal H_{\ell,s}^\circ$ 的 Levi 子群。它到 $\mathcal G_\ell^{\mathrm{red}}$ 的核为正规幺幂子群，故平凡。因此

$$
\dim\mathcal H_{\ell,s}^{\mathrm{red}}\le
\dim\mathcal G_\ell^{\mathrm{red}}\le D_*.
$$

等维迫使 Levi 子群满射到整个连通约化商。于是 $\mathcal H_{\ell,s}^\circ\to\mathcal G_\ell^{\mathrm{red}}$ 满射，核恰为其幺幂根基，诱导约化商、半单商、单连通覆盖的同构。该诱导同构定义在 $\mathbb Q_\ell$ 上，与 Levi 的选择无关。数域闭纤维的 $\Gamma_{\ell,s}^{\mathrm{sc}}$ 因此包含于泛点的 $\Gamma_\ell^{\mathrm{sc}}$，后者紧，用第 11.1 节的极大性即得结论。

### 11.3. 自守有理系的同类结论

对第 9 节有理系按 [Hui 定理 3.1、4.1](https://arxiv.org/pdf/2208.04002#page=13) 取固定有限扩张，在其上使用 (10)。这给出 [Hui–Larsen 定理 1.5](https://arxiv.org/pdf/1707.07366#page=6) 的 (g)。其余条件依次由 Zariski 稠密、形式双特征相同、导出群是 Nori 群、半单约化保持特征多项式、剩余像指数有界、连通中心的权有界得到。最后一点可从极大环面权有界且根为权差推出，连通中心为根的公共核的单位分支。因此该有理系在同一单连通逆像意义下也有余有限极大性。这里没有将其改写成每个系数处的全一般线性群满射。

## 12. 复核入口与边界

| 需复核的环节 | 在本文的位置 | 可对照的原始输入 |
|---|---|---|
| 同一矩形族跨层、跨模数使用 | 第 2、6 节 | [II 的统一选取](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026/build/main.tex#L4143-L4155)、[I 的升层相容性](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L6917-L6938) |
| 守卫如何限制 Frobenius 标号 | 第 4.2、8 节 | [I 的局部代价](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L2491-L2558) |
| 整箭头能否使用同一个多项式 | 第 4.2、5 节 | [I 的振幅判据](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L4731-L4759)、[II 的整系数框架](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026/build/main.tex#L5549-L5578)、[II 的统一损失引理](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026/build/main.tex#L28030-L28040) |
| 细层没有丢失旧接触像 | 第 6.2 节的式 (8) | [I 的接触规则](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L5782-L5815)、[正则性和交](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L6075-L6092) |
| 张量次数与系数素数的量词次序 | 第 10、11 节 | [Hui 定理 2.4](https://arxiv.org/pdf/2208.04002#page=9) 和 [Hui–Larsen 定理 1.2](https://arxiv.org/pdf/1707.07366#page=5) |

[有限维检查脚本](check_contact.py) 可在本目录用命令 `python3 check_contact.py` 运行。它检查三个字母的对称群及循环子群的迹表、Smith 核长和坐标商模型中的分块核不等式。脚本未构造 SAC 的算术截面，也未验证任何大素数上的算术等式。本文未作形式化验证，不据此主张首证。
