# 剩余不可约性的例外素数上界

研究记录。下文给出一条条件性推导，尚未独立审阅。目标猜想要求例外集有限。这里得到的界仍允许无限例外。

后续的[逐素数候选证明](contact-rank.md)另用 SAC 的整系数比较处理稀疏例外集。两份笔记的假设不同。

## 1. 命题与输入

设 $F$ 是全实域或 CM 域， $\pi$ 是 $\mathrm{GL}_ n(\mathbb A_F)$ 的正则代数、可极化尖点自守表示。考虑其通常的半单相容系 $\rho_{\pi,\lambda}$，系数域 $E$ 可固定放大。令

$$
B_\pi(X)=\mathrm{card}\lbrace \ell\le X:\ \text{存在 }\lambda\mid\ell,\quad
\bar\rho_{\pi,\lambda}^{\mathrm{ss}}\text{ 在代数闭包上可约}\rbrace.
$$

这里数有理素数， $\lambda$ 遍历所有剩余次数。取以下两个输入。

1. 对所有数域的 Dedekind zeta 函数假设 GRH。可对照 [OpenAI 的 ATG 预印本主定理](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L104-L107)。
2. 假设每个 $\rho_{\pi,\lambda}$ 绝对不可约，且下述有理系 $R_\ell$ 的特征零代数单值群 $G_\ell$ 的维数与 $\ell$ 无关。允许这两个断言有有限个例外。可用 [OpenAI VII 的自守表示定理](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/build/main.tex#L6902-L6993) 和 [连通单值群定理](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/build/main.tex#L7316-L7325) 作为候选来源。本文不认证这些预印本。

**条件性结论**

$$
B_\pi(X)\le B_\pi^{\mathrm{cyc}}(X)\ll_{\pi,F,E}\sqrt X .
$$

这里 $B_\pi^{\mathrm{cyc}}$ 将检验群换成 $\mathrm{Gal}(\overline F/F(\zeta_\ell))$，其中 $\zeta_\ell$ 是本原 $\ell$ 次单位根。

取对偶并作统一 Tate 扭转，使算术 Frobenius 的好特征多项式整且纯。此操作保持绝对不可约性和剩余绝对不可约性。这个归一化来自纯性、固定 Hodge–Tate 权与好处 crystalline 比较，见上述自守表示定理证明。下文称归一化后的表示为 $V_\lambda$。定义

$$
R_\ell=\bigoplus_{\lambda\mid\ell}
\mathrm{Res}_ {E_\lambda/\mathbb Q_\ell} V_\lambda,\qquad
N=n[E:\mathbb Q].
$$

特征多项式为各系数嵌入所得多项式的积，在 $\mathbb Z[T]$ 中，维数为 $N$。限制到任一固定有限扩张后同样成立，在好处只需将原根取剩余次数次幂。系的纯性与整性足以给出下文所用的高度界。特征零群维数的假设用在这个可能可约的有理系上，不能只对单个 $\lambda$ 的表示作此假设。

## 2. 代数包络与不可约性

用 [Hui，定理 3.1、2.11(i)–(vi)、4.1](https://arxiv.org/pdf/2208.04002#page=13)。定理 4.1 验证局部条件，限制标量时可将各嵌入的权界与有限扩张统一。存在固定有限 Galois 扩张 $L/F$，使得对所有充分大的 $\ell$，以下性质成立。记 $\Gamma_K=\mathrm{Gal}(\overline F/K)$。

- $R_\ell(\Gamma_L)$ 的 Zariski 闭包是 $G_\ell^\circ$。
- 在剩余半单化上， $J_\ell=\bar R_\ell^{\mathrm{ss}}(\Gamma_L)$ 落在连通约化包络 $H_\ell(\mathbb F_\ell)$ 中，指数一致有界。 $H_\ell\subseteq\mathrm{GL}_ {N,\mathbb F_\ell}$ 的自然表示半单。 $J_\ell$ 与 $H_\ell$ 有相同的交换子代数。
- 包络与 $G_\ell^\circ$ 的形式双特征相同且与 $\ell$ 无关。特别地，绝对秩同为 $r$，几何极大环面在自然表示上的权重多重集只有有限种整等价类型。

置

$$
s(H)=r+\mathrm{card}\Phi_H^+=\frac{\dim H+r}{2},\qquad
s_0=\frac{\dim G_\ell^\circ+r}{2}.
$$

这里 $\Phi_H^+$ 是任选的正根集。令 $\mathcal B=\lbrace \ell:s(H_\ell)\ne s_0\rbrace$，把所有固定的小素数例外也加入其中。

### 2.1. 等维时的下降

由 [Hui，命题 3.5 和 3.7](https://arxiv.org/pdf/2208.04002#page=16)，有限扩张后有 $G_\ell^\circ$ 的约化整模型，特殊纤维记为 $D_\ell$，以及连通子群 $U_\ell\subseteq D_\ell$。 $U_\ell$ 在自然空间上作用的半单化给出 $H_\ell$ 的表示，故

$$
\dim H_\ell\le\dim U_\ell\le\dim D_\ell=\dim G_\ell^\circ.
$$

第一步可将合成列取成块上三角，映到各对角块，像的维数不增加。若 $\ell\notin\mathcal B$，则 $U_\ell=D_\ell$。此时 $H_\ell$ 的表示就是整模型特殊纤维表示的半单化。

此半单化的交换子代数维数与一般纤维相同。理由如下。整模型分裂后，两纤维的权重多重集相同。连通群的可能根数据与自然表示的最高权只有有限种。具体地，权生成特征格，根属于自然表示的权差，Weyl 群忠实地置换有限权集，故根及相应反射只有有限种，从而余根也只有有限种。对这有限组最高权，充分大特征下 Weyl 模是单的。可由固定整 Weyl 格在特征零的绝对不可约性看出，对每个维数的真子空间，相应稳定子空间条件在 Grassmann 簇中闭，投影到底的像闭且不含一般点。亦可用最低 alcove 判别。于是不可约角色与特征零 Weyl 角色相同。由角色的线性无关性，两边各不可约重数相同。结合交换子代数比较，得到

$$
\dim\mathrm{End}_ {\Gamma_L}(\bar R_\ell^{\mathrm{ss}})
=\dim\mathrm{End}_ {\Gamma_L}(R_\ell).
$$

说明这足以处理 $\Gamma_F$，即使某个 $V_\lambda$ 在 $\Gamma_L$ 上分裂。标量扩张到足够大的有限局部域，取任一 $\Gamma_F$ 稳定格 $M$，约化记作 $D$，在代数闭包上算维数。 $\Gamma_L$ 正规，Clifford 理论给出 $\bar R_\ell^{\mathrm{ss}}|_ {\Gamma_L}\simeq(D|_ {\Gamma_L})^{\mathrm{ss}}$。令 $m_i$ 和 $a_i$ 分别为 $D|_ {\Gamma_L}$ 中单模 $S_i$ 的合成重数和底部半单子模中的重数。饱和性给出整交换子代数约化后的单射，而沿源模合成列对 $\mathrm{Hom}(-,D)$ 使用左正合性给出

$$
\dim\mathrm{End}_ {\Gamma_L}(R_\ell)
\le\dim\mathrm{End}_ {\Gamma_L}(D)
\le\sum_i m_i a_i\le\sum_i m_i^2
=\dim\mathrm{End}_ {\Gamma_L}(R_\ell).
$$

故 $D|_ {\Gamma_L}$ 半单，且交换子代数的约化单射是同构。取 $\ell\nmid [L:F]$，平均投影使 $\Gamma_F/\Gamma_L$ 的不变量与约化交换，也可将任一 $\Gamma_L$ 等变的子模投影平均成 $\Gamma_F$ 等变的投影。因此 $D$ 在 $\Gamma_F$ 上半单且其交换子代数也与约化交换。格可以按系数嵌入作直和，对相应幂等元取角代数。每个特征零直和项的交换子代数维数为 1，剩余项亦然。半单性遂给出所有 $\lambda\mid\ell$ 的剩余绝对不可约性。

### 2.2. 初始密度

对限制到 $L$ 的有理系使用 [Patrikis–Snowden–Wiles，定理 1.7](https://arxiv.org/pdf/1605.03936#page=3)。在密度一的 $\ell$ 上，像在某个约化模型的整点中指数一致有界。光滑约化到有限域点满射，核为 $\mathrm{pro}\text{-}\ell$。映到 $J_\ell$ 的核也为 $\mathrm{pro}\text{-}\ell$，因为格的主同余核为 $\mathrm{pro}\text{-}\ell$，半单化在有限像上额外杀掉的核为幺幂群。一个紧群的两个有限商若核均为 $\mathrm{pro}\text{-}\ell$，则群阶的去 $\ell$ 部分相同，只需比较核的交给出的共同商。

由 [Steinberg 阶公式](https://www.math.uni-bielefeld.de/~baumeist/sommerschule/michel2.pdf#page=4)，秩为 $r$ 的连通约化群 $H$ 满足 $|H(\mathbb F_\ell)|_ {\ell'}\asymp\ell^{s(H)}$，常数在此一致。两个指数界给出 $\ell^{s(H_\ell)}\asymp\ell^{s_0}$，整数指数遂相等。因此 $\mathcal B$ 的密度为零。后文甚至只需 Dirichlet 密度为零。

### 2.3. 分圆限制

对充分大的 $\ell$，假设 $D_\lambda$ 是第 2.1 节得到的绝对不可约剩余项。令 $A=\Gamma_F/\Gamma_{F(\zeta_\ell)}$，它是阶为 $\ell-1$ 的循环群，因为 $\ell$ 在 $F$ 中未分歧。若限制后可约，正规性使限制半单，故限制后的交换子代数维数大于一。 $A$ 在这个代数上共轭作用，不变子空间只有标量。于是存在非平凡特征 $\eta$ 使 $D_\lambda\simeq D_\lambda\otimes\eta$。取行列式见 $\eta$ 的阶 $d$ 整除 $n$。

在任一 $\ell$ 上方的惯性群上，模 $\ell$ 分圆特征满射， $\eta$ 仍有阶 $d$。用第 2 节的有界温惯性权条件，在一个公共分圆扭转后，把惯性半单化的所有特征写成同一个级别 $h$ 的基本特征的幂。可取各级别的公倍数，升高到公倍数时只会重复原有的 $\ell$ 进数字。按基本特征的定义，各指数除以 $\ell^h-1$ 后在 $\mathbb R/\mathbb Z$ 中均落入长度至多 $C/(\ell-1)$ 的同一段弧。乘上 $\eta$ 是平移一个阶 $d$ 的非零元素，离零至少 $1/d\ge1/n$。当 $\ell$ 充分大时两弧不交，与自扭转同构矛盾。若基本特征约定取逆，改用相反的弧即可。

## 3. 从有限域 Frobenius 谱读出群维数

### 3.1. 反射群陪集

令 $H=H_\ell$， $T$ 为有理极大环面， $V=X^*(T)\otimes\mathbb C$， $W$ 为 Weyl 群， $\theta$ 为环面字符格上的有限阶 Galois 作用。用算术 Frobenius，改用其逆不改变有理表示的谱。按 Lang–Steinberg 定理，有理极大环面的 $H(\mathbb F_\ell)$ 共轭类由 $W\theta$ 中的 $W$ 共轭类参数化。选择共轭元 $g$ 使 $g^{-1}\mathrm{Frob}(g)$ 代表 $w\in W$ 便得到相应的环面。每个环面上的有限阶作用在权重集上是一个置换，故其阶整除 $b=N!$。

对每个 $\zeta^b=1$ 定义

$$
d_\zeta(H)=\max_{w\in W}\dim_\mathbb C\ker(w\theta-\zeta I).
$$

**关键恒等式**（反射陪集的最大特征空间公式）

$$
\sum_{\zeta^b=1}d_\zeta(H)=s(H).
$$

在这里给出证明。由反射群不变量定理， $\mathbb C[V]^W$ 是 $r$ 个齐次生成元的多项式环。可选取生成元 $f_i$ 使 $f_i(\theta x)=\epsilon_i f_i(x)$。这是因为在正次理想模其平方中可逐次选取特征基，再由有限阶作用等变提升。记 $e_i=\deg f_i$。商映射 $f$ 有限满射，纤维是 $W$ 轨道。存在 $w$ 使 $w\theta x=\zeta x$ 当且仅当 $f(\theta x)=f(\zeta x)$，即所有 $\epsilon_i\ne\zeta^{e_i}$ 对应的坐标消失。比较维数得到

$$
d_\zeta=\mathrm{card}\lbrace i:\epsilon_i=\zeta^{e_i}\rbrace.
$$

这个论证对任意非零复数 $\zeta$ 都成立，故右边非零时 $\zeta^b=1$。求和得到 $\sum_i e_i=r+\mathrm{card}\Phi_H^+$。最后一步也可由 Molien 公式在 $t=1$ 的两个首项得到，恒等元贡献最高阶极点，次高阶来自每个反射的 $1/2$，与 $\prod_i(1-t^{e_i})^{-1}$ 的展开比较即得。中心方向贡献次数一。该公式与 [Lehrer–Springer 的反射陪集理论](https://www.cambridge.org/core/journals/canadian-journal-of-mathematics/article/reflection-subquotients-of-unitary-reflection-groups/22B10EB476DB2D2699E358E5CA06E4D7) 一致。

### 3.2. 有界关系

设 $a_1,\dots,a_N$ 是特征多项式的根，按重数列出，均非零。取全系固定的整数 $M_0\ge1$，定义

$$
U(a)=\mathbb Q^N\big/
\mathrm{span}_ {\mathbb Q}
\lbrace u\in\mathbb Z^N:\Vert u\Vert _\infty\le M_0,\ \prod_j a_j^{u_j}=1\rbrace.
$$

在有限域情形， $\ell$ 次幂置换根，在 $U(a)$ 上的特征多项式称为 $\sigma(a)$。任意重复根间的换位在此商上平凡，故没有编号问题。所有可能的 $\sigma$ 形成一个固定有限集 $\mathcal S$，因为次数至多 $N$ 且特征值阶整除 $b$。在数域情形，分裂域的每个自同构也同样给出一个 $\sigma$。

把自然表示的各权记为 $\chi_j$，取 $M_0$ 足够大，使 $e_j\mapsto\chi_j$ 的有理核由界内整关系张成，对特征零群和包络的所有极大环面都用同一个界。这来自形式特征的有界性和权生成特征格。若 $t\in T(\mathbb F_\ell)$，排除以下情形。

- 有根 $\alpha$ 满足 $\alpha(t)=1$。
- 存在界内关系向量 $u$ 使 $\chi=\sum_j u_j\chi_j\ne0$ 但 $\chi(t)=1$。

对剩余的 $t$， $U(a)$ 就是 $X^*(T)\otimes\mathbb Q$，谱恰好给出环面 Galois 作用的特征多项式。排除第一种情形保证 $t$ 正则半单，因而有唯一包含它的极大环面。

每个排除条件至多占 $O(1/\ell)$。事实上， $T(\mathbb F_\ell)$ 的字符群用格模 $(\ell\phi-I)X^*(T)$ 描述，其中 $\phi$ 是有限阶作用或其逆。对任何有界非零字符 $\chi$，若 $m\chi=(\ell\phi-I)y$ 且 $m>0$，则 $y\ne0$。用 $\phi$ 不变范数得到 $m\Vert \chi\Vert \ge(\ell-1)\Vert y\Vert$，即字符在有限群上的阶 $\gg\ell$。权、根与 $\phi$ 的整矩阵均只有有限种可能。由于 $J_\ell$ 指数有界，同一比例界也适用于 $J_\ell\cap T(\mathbb F_\ell)$。

### 3.3. 固定次数的插值

在 $J=J_\ell$ 上按计数概率抽取元素，记谱分布为 $p_\ell=(p_{\ell,\sigma})_ {\sigma\in\mathcal S}$。把所有有理极大环面按 $J$ 共轭分轨道，每个轨道取一个 $T$。每个 $H(\mathbb F_\ell)$ 轨道至多分裂为 $[H(\mathbb F_\ell):J]$ 个 $J$ 轨道。故总轨道数一致有界。每个 $J$ 轨道中，符合上一节条件的元素贡献的概率为

$$
\frac{|J|}{|N_J(T)|}
\frac{|J\cap T(\mathbb F_\ell)|}{|J|}
(1+O(1/\ell))
=\frac{1}{b_T}(1+O(1/\ell)),
\qquad b_T=[N_J(T):J\cap T(\mathbb F_\ell)]\le |W|.
$$

这些元素没有重复计数。为控制没有计数的部分，先对 $H(\mathbb F_\ell)$ 做同一计算。此时 $b_T=|C_W(w\theta)|$，由有理正规化子序列和环面上的 Lang 定理得到。对所有轨道的 $1/b_T$ 求和恰为一。因此整个群中未计入部分占 $O(1/\ell)$，由指数界对 $J$ 也成立。

将每个 $1/b_T$ 计入其环面谱所对应的坐标，得到向量 $p_\ell^*$。于是

$$
p_\ell=p_\ell^*+O(1/\ell).
$$

向量 $p_\ell^*$ 只取有限多个值，支集是 $W\theta$ 的全部特征多项式。这里不需要 $J$ 正规。对支集取每个单位根的最大重数，再求和，由第 3.1 节恰好得到 $s(H_\ell)$。在这有限组有理向量上作多项式插值，存在一个固定有理多项式 $P$ 满足

$$
P(p_\ell)=\mathbf 1_{\mathcal B}(\ell)+O(1/\ell).
$$

例如，选一个将有限向量集分开的有理线性泛函，再对其值作一元 Lagrange 插值。所有次数和常数均与 $\ell$ 无关。

## 4. 在两个素数变量之间交换平均

固定非负光滑函数 $f$，支集紧含于 $(0,\infty)$，在 $[1,2]$ 上至少为一。记

$$
\mathbb E_X a=\frac{\sum_\ell f(\ell/X)\log\ell\ a(\ell)}
{\sum_\ell f(\ell/X)\log\ell},\qquad B(X)=\mathbb E_X\mathbf 1_{\mathcal B}.
$$

分母为 $\asymp_f X$。下面比较 $B(X)$ 与 $B(X^2)$。

### 4.1. 在底域抽样

同时考虑两个窗口中的所有有理素数 $\ell\ll_f X^2$。固定充分大的常数 $A$，置 $Y=X^A$。在 $L$ 的范数介于 $Y$ 与 $2Y$ 之间的好素理想 $v$ 中，按 $\log Nv$ 加权抽样。同一个样本空间用于两个窗口。记 $P_v(T)$ 为 $R_\ell$ 在该处的公共多项式， $\sigma_v(\ell)$ 为 $P_v\bmod\ell$ 的第 3.2 节谱。则一致地有

$$
\Pr_v[\sigma_v(\ell)=\sigma]=p_{\ell,\sigma}+O(X^{-2}).
$$

确实， $J_\ell$ 切出的 $L$ 上 Galois 扩张次数不超过 $\ell^{N^2}$，只在固定有限集合与 $\ell$ 上分歧。设其绝对次数为 $d$，则绝对判别式对数 $\ll d(1+\log\ell+\log d)$。可由局部不同指数 $\le e-1+e v_p(e)$ 对所有分歧素数求和得到，粗略地换成 $O(d\log^2(2d\ell))$ 也足够。应用 [Grenié–Molteni，定理 1.1](https://arxiv.org/pdf/1709.07609#page=2)，按共轭类求和，减去素幂和分歧项，概率误差为

$$
O\big(Y^{-1/2}X^{C_N}\log^2(XY)\big)
$$

其中 $C_N$ 固定。取 $A>\max(2C_N+6,2[L:\mathbb Q]+1)$，从而抽到的 $v$ 也不在两个窗口中任何 $\ell$ 的上方。谱只依赖共轭类。这一步没有假定不同 $\ell$ 的表示独立。

将 $P$ 展开成单项式，令 $k=\max(1,\deg P)$。每一项用 $k$ 次独立抽样的相应坐标指示函数之积表示，不用的样本忽略。故存在有界函数 $Q$ 使

$$
\mathbf1_{\mathcal B}(\ell)
=\mathbb E_{\mathbf v}\ Q(\sigma_{v_1}(\ell),\ldots,\sigma_{v_k}(\ell))
+O(1/\ell+X^{-2}).
$$

尽管 $k$ 可能很大，它不随 $X$ 增长。

### 4.2. 在系数素数上求和

固定 $\mathbf v$，令 $K$ 是这 $k$ 个整多项式在 $\mathbb Q$ 上的联合分裂域， $D=\mathrm{Gal}(K/\mathbb Q)$。有

$$
[K:\mathbb Q]\le(N!)^k,\qquad \log|\mathrm{disc}(K)|\ll\log X.
$$

每个根的所有共轭大小至多为 $X^{O(1)}$。在 $K$ 中取由这些整根生成的有界次数单项式组成的有理基，使用迹配对判别式即得第二式。这样允许多项式有重根。

对每个 $P_{v_i}$ 的根列 $a$，考察所有 $\Vert u\Vert _\infty\le M_0$ 对应的非零代数整数

$$
\prod_{u_j>0}a_j^{u_j}-\prod_{u_j<0}a_j^{-u_j}.
$$

把这些数和各根的非零绝对范数，以及 $|\mathrm{disc}(K)|$ 相乘。所得整数的对数为 $O(\log X)$。仅排除其素因子即可保证短关系约化前后完全一致，根间相等关系也在其中。对所有其余 $\ell$， $\sigma_{v_i}(\ell)$ 正好是 $\mathrm{Frob}_ \ell$ 在数域版本的商空间上的谱。这里每个 $v_i$ 都使用同一个 $K$ 中的 Frobenius。

所以样本函数等于 $D$ 上的有界类函数 $q_{\mathbf v}$ 在 $\mathrm{Frob}_ \ell$ 的取值，除去总对数权 $O(\log X)$。这个类函数在换成同一个循环子群的另一生成元时不变，因为所有商空间都是有理表示，互素次幂保持其谱。因此它可写成循环子群 $C\le D$ 的陪集置换角色 $\mathrm{Ind}_ C^D 1$ 的线性组合。直接将行列按循环子群的共轭类和阶排列，在各代表的生成元处求值，所得矩阵为对角非零的三角矩阵。由于群阶有界，系数一致有界。

对任何这样的置换角色，在未分歧素数处的取值等于 $K^C$ 中其上剩余次数一的素理想数。对任意 $Z=X,X^2$，在 $M=K^C$ 上使用光滑素理想公式

$$
\sum_{\mathfrak p\subset\mathcal O_M}
 f(N\mathfrak p/Z)\log N\mathfrak p
=Z\int_0^\infty f(t)\ dt+
 O_f\big(\sqrt Z(\log|\mathrm{disc}(M)|+[M:\mathbb Q]\log(2Z))\big).
$$

这里和式取非零素理想。为说明对数损失，用 Mellin 反演对 $-\zeta'_ M/\zeta_M$ 移线至 $\Re s=-1/2$，主项来自 $s=1$。GRH 下每个非平凡零点贡献绝对值至多 $C_{f,3}\sqrt Z(1+|\Im\rho|)^{-3}$。单位高度内零点数为 $O(\log|\mathrm{disc}(M)|+[M:\mathbb Q]\log(3+|\Im\rho|))$，可在 $2+it$ 对完成函数取对数导数实部得到。新直线上用函数方程和绝对收敛区的对数导数，零点 $s=0$ 贡献为 $O_f([M:\mathbb Q]+1)$。素幂及剩余次数大于一的项共 $O_f([M:\mathbb Q]\sqrt Z\log(2Z))$，分歧素数的去除花费 $O_f([M:\mathbb Q]\log|\mathrm{disc}(M)|)$。子域判别式由塔公式控制。此处只用了 Dedekind zeta 的 GRH。

将公式在线性组合中使用，置换角色在群上的均值为一，对分母用 $M=\mathbb Q$。于是

$$
\mathbb E_Z Q(\sigma_{v_1}(\ell),\ldots,\sigma_{v_k}(\ell))
=\frac1{|D|}\sum_{g\in D} q_{\mathbf v}(g)+O\left(\frac{\log X}{\sqrt Z}\right).
$$

误差对样本一致。两个窗口使用同一批样本和同一类函数，右边的群均值完全抵消。交换有限求和并用第 4.1 节，得到

$$
|B(X)-B(X^2)|\ll\frac{\log X}{\sqrt X}.
$$

### 4.3. 迭代与去权

若使用自然密度零，则 $B(X^{2^j})\to0$，对 $j\ge0$ 迭代即可。若只有 Dirichlet 密度零，对每一对 $X\le Z\le X^2$ 同一论证给出同一误差上界，抽样尺度仍为 $X^A$。从 $X$ 开始反复平方并以最后一个窗口接至任意 $Z\ge X$，得到

$$
\sup_{Z\ge X}|B(Z)-B(X)|
\ll\sum_{j\ge0}\frac{2^j\log X}{X^{2^j/2}}
\ll\frac{\log X}{\sqrt X}.
$$

故 $B$ 有极限。若极限为正，取公比大于 $f$ 的支集端点比的几何数列，各不交窗口至少有 $\gg Z/\log Z$ 个例外素数。对其 $\ell^{-s}$ 求和将给出正的下 Dirichlet 密度，矛盾。因此 $B(X)\ll X^{-1/2}\log X$。由 $f|_ {[1,2]}\ge1$，

$$
\mathrm{card}\lbrace \ell\in\mathcal B:X\le\ell\le 2X\rbrace
\ll B(X)X/\log X\ll\sqrt X .
$$

二进分段求和并用第 2.1、2.3 节，得到第 1 节的条件性结论。

## 5. 与 Larsen 极大性问题的关系

令 $\Gamma_\ell=R_\ell(\Gamma_L)$，取 $G_\ell^\circ$ 到其伴随群的投影。记 $\Gamma_\ell^{\mathrm{sc}}$ 为投影像在导出群的单连通覆盖 $(G_\ell^\circ)^{\mathrm{sc}}(\mathbb Q_\ell)$ 中的全逆像。这里的极大性结论针对这个逆像。

**条件性推论**　除去至多 $O(\sqrt X)$ 个 $\ell\le X$， $\Gamma_\ell^{\mathrm{sc}}$ 是超特殊极大紧子群，且 $(G_\ell^\circ)^{\mathrm{der}}$ 未分歧。

应用 [Hui–Larsen，定理 1.5](https://arxiv.org/pdf/1707.07366#page=6) 的逐素数形式，群取 $G_\ell^\circ,H_\ell$，取 $\Gamma_\ell$ 的任一稳定 $\mathbb Z_\ell$ 格， $\phi$ 取该格约化的半单化。逐项说明其假设。

- (a) 为 Zariski 闭包的定义，(b) 来自形式双特征相等。
- (c) 由 Hui 定理 3.1 引用的 2.11(i)，导出群是 Nori 群，因而由截断指数的一参数子群生成。
- (d) 半单化不改变特征多项式，(e) 为一致指数界。
- (f) 连通中心在极大环面中是所有根之核的交的单位分支。权有界且根取自有限个权差，故限制到连通中心的形式特征也一致有界。
- (g) 是第 2.1 节在 $\Gamma_L$ 上的交换子代数维数等式。它对 $\ell\notin\mathcal B$ 成立。

因此该判据中“充分大”的阈值可固定，适用第 4 节的同一例外集界。这里无需假定 $R_\ell$ 或其任何给定直和项不可约。

还有一个几何特例。对数域上光滑射影簇 $Y$ 和固定 $i$，用

$$
R_\ell=\left(H^i_{\text{ét}}(Y_{\overline F},\mathbb Q_\ell)^\vee\right)^{\mathrm{ss}} .
$$

在 Dedekind GRH 和此系特征零群等维性下，同一推论成立。这里取几何上同调的特征零半单化，未主张原上同调的半单性。好处纯整相容性来自光滑与固有基变换与 Weil 猜想，crystalline 比较和固定 Hodge 数给出第 2.2 节所需的条件。包络可直接使用 [Hui，定理 2.11](https://arxiv.org/pdf/2208.04002#page=12)，其证明所用的局部条件见该文注记 2.12 和第 3.1 节。第 2.1 节仅用到 $\Gamma_L$ 上的交换子代数维数等式。这个推论是对 [Larsen 极大性猜想](https://arxiv.org/pdf/1707.07366#page=4) 的数量估计，仍未给出有限例外。

## 6. 单个系数素数的精确判据

给定 $\ell$ 和 $A$，只取 $L$ 上 $\ell^A\le Nv\le2\ell^A$ 的好素理想。根列 $a_v$ 来自整多项式 $P_v$， $\bar a_v$ 是其模 $\ell$ 的根列。保留 $\dim U(\bar a_v)=r$ 的 $v$。定义

$$
D_\ell(A)=\sum_{\zeta^{N!}=1}
 \max_{\substack{v\ \text{保留}}}
 \mathrm{mult}_ \zeta(\sigma_v(\ell)),
$$

空集上的最大值取零。这里 $\mathrm{mult}$ 表示某个根在特征多项式中的重数。

**断言**　存在固定 $A>1$，对每个充分大的 $\ell$ 都有 $D_\ell(A)=s(H_\ell)$。此外，对每个保留的 $v$， $\ell$ 在 $P_v$ 的分裂域中未分歧， $\sigma_v(\ell)$ 就是该数域的 Frobenius 在 $U(a_v)$ 上的谱。

事实上，剩余元素的半单部分属于某个有理极大环面。所有来自环面权的关系都在 $U(\bar a_v)$ 中消失，故这是环面有理特征空间的商，维数至多 $r$。若维数为 $r$，这个商映射是同构，并与 Frobenius 相容。即使某一特殊取值增加了冗余关系，也不会把不存在于环面上的谱计入最大值。反过来，第 3.3 节证明所有环面谱都以一致正比例出现。取第 4.1 节的 $X=\ell$，有效 Chebotarev 保证每个谱都有来自第 3.2 节未排除元素的代表。这证明等式。

在特征零中， $R_\ell(\mathrm{Frob}_ v)$ 的半单部分也属于秩 $r$ 的极大环面，因为 $v$ 是 $L$ 的素理想。故 $\dim U(a_v)\le r$。约化只能增加短关系，因此对保留的 $v$ 有

$$
r\ge \dim U(a_v)\ge \dim U(\bar a_v)=r .
$$

两个关系空间相同，都是特征零环面权映射的核。若两个根约化后相同， $e_i-e_j$ 属于此核，两个原根已经相同。因而分裂域在 $\ell$ 的惯性群固定每个根，得到未分歧性与谱的相容性。

于是只要对每个充分大的 $\ell$ 用公共整多项式证明 $D_\ell(A)\ge s_0$，就能同时推出剩余绝对不可约和上述极大性。这是更强的充分条件，未证明它是单纯剩余不可约的必要条件。它精确等价于排除包络维数下降。算术困难在于检验的下界需要独立于 $H_\ell$ 的信息。用剩余表示自身的 Chebotarev 只能得到 $D_\ell(A)=s(H_\ell)$。

## 7. 结论边界

整个论证的定量部分对满足上述相容性、局部条件、特征多项式高度界和特征零群等维性的有理系同样适用。它控制的是剩余包络维数下降的有理素数，也同时控制特征零绝对不可约直和项约化后分裂的素数。没有要求连通分支在单个直和项上不可约。

第 4 节的误差仍足以容纳孤立的坏素数。特别是上界 $O(\sqrt X)$ 对一个任意稀疏的无限例外集完全可能成立。

[有限检查](check_spectra.py) 使用精确的循环分解核对若干反射陪集的谱公式，并在 $\mathrm{Sp}_ 4$ 与 $\mathrm{SL}_ 2\times\mathrm{SL}_ 2$ 这个同秩例子上检验插值，其中包括 Frobenius 交换两因子的情形。有限检查不涉及数域上的解析估计。

本记录没有独立验证上述外部预印本，也未确定数量界的文献优先权。
