# Finite Notes · 数学札记

[English](README.md) · [如何提交反例](CONTRIBUTING.md)

我是 Suvun。这里收录算法、离散数学与优化札记。每篇从一个具体问题开始，附上证明、可直接运行的程序和预期输出。

## 第 8 篇 · AdaBoost 步长放大 50%，间隔会怎样？

四条规则各错一个不同的样本，每轮挑加权错误率最低的一条。把标准步长乘以 1.5，指数损失仍趋于零，归一化最小间隔的极限却从 **1/2 降到 1/3**。精确极限只对文中这族样本成立。

[手算四轮](notes/P020/README.zh-CN.md) · [英文证明草稿](notes/P020/proof.md) · [预期输出](notes/P020/expected.txt)

在仓库根目录运行 `python3 -I -B notes/P020/check.py`，最后应显示 `PASS`。

## 第 7 篇 · 奇分拆里最大的数出现了几次？

把 5＋5＋1＋1＋1 变成 7＋4＋2，两个 5 都消失了。沿着 Wang 和 Zhang 给出的映射反查，三个位置的正余数是 1、2、2。最大值 **2** 恰好找回了 5 的重数。

[七轮手算](notes/P001/README.zh-CN.md) · [英文证明草稿](notes/P001/proof.md) · [预期输出](notes/P001/expected.txt)

在仓库根目录运行 `python3 -I -B notes/P001/check.py`，最后应显示 `PASS`。

## 第 6 篇 · 相邻比较换个次序，倒序输入还最慢吗？

排 4231，每遍把相邻位置各比一次。两个方向的冒泡都要 **3 遍**，先比两端再比中间只要 **2 遍**。固定次序反复扫描，倒序排列始终是最慢的输入之一。

[手算 P016](notes/P016/README.zh-CN.md) · [证明](notes/P016/proof.md) · [预期输出](notes/P016/expected.txt)

在仓库根目录运行 `python3 -I -B notes/P016/check.py`，最后应显示 `PASS`。

## 第 5 篇 · 一维逻辑回归的收敛分界线为何在 5.025 附近？

只拟合一个权重，无截距、无正则。带符号特征非零且正负都有。用全量梯度，步长取 γ 除以最优点曲率，0 < γ < 2。特征绝对值最大与最小之比为 **5** 时，从任意初值都能收敛。比值为 **6** 时，能构造出在两点间往返的例子。

[手算 P004](notes/P004/README.zh-CN.md) · [证明](notes/P004/proof.md) · [预期输出](notes/P004/expected.txt)

在仓库根目录运行 `python3 -I -B notes/P004/check.py`，最后应显示 `PASS`。

## 第 4 篇 · 公因数博弈里，为什么会多出半个单位？

两人同时从 2 到 437 各选一个数。只要有大于 1 的公因数，甲就得 1 分。甲能保证的最高期望得分是 **2/153**。三个乘积 323、391、437 解释了倒数里的那半份。

[手算 P022](notes/P022/README.zh-CN.md) · [证明](notes/P022/proof.md) · [预期输出](notes/P022/expected.txt)

在仓库根目录运行 `python3 -I -B notes/P022/check.py`，最后应显示 `PASS`。

## 第 3 篇 · 交换两列，秩相关差多少？

同样六对数据，按 X 排，Y 的名次是 1、6、2、5、3、4。交换顺序，Chatterjee 秩相关从 −2/7 变成 8/35。**18/35** 正是六对无并列数据能达到的最大差。

[手算 P021](notes/P021/README.zh-CN.md) · [证明](notes/P021/proof.md) · [预期输出](notes/P021/expected.txt)

在仓库根目录运行 `python3 -I -B notes/P021/check.py`，最后应显示 `PASS`。

## 第 2 篇 · 260 个点，每点只连 3 条边

同样的 390 条边，接成长梯首尾相连，最远要走 66 步。另一种接法只需 8 步。三份边表和一个离线交互图让你逐点验证。

![从 0 出发的 9 个距离层](notes/graphs/layers.png)

[读文章](notes/graphs/guide.zh-CN.md) · [边表和验证方法](notes/graphs/README.md) · [下载后打开交互图](notes/graphs/explore.html)

## 第 1 篇 · 排序窗口每次移动几格最省？

从左往右，用宽度为 20 的窗口反复排序 1,000 个倒序的数。每遍第一次碰到末端就停。步长 10 要排 **9,801** 次，步长 13 只要 **5,929** 次，步长 14 又回升到 **5,964** 次。

![步长 8 到 16 的窗口排序总次数，步长 13 最少](notes/P017/strides.svg)

[读中文札记](notes/P017/README.zh-CN.md) · [读英文证明](notes/P017/proof.md) · [查看 19 种步长](notes/P017/demo.txt)

这里每个窗口都能精确排序。次数变化无法直接换算为大模型的费用、延迟或排序质量。

## 在本机复算

在仓库根目录用 Python 3.9 及以上版本运行，只需标准库。

~~~sh
python3 -I -B notes/graphs/check.py
python3 -I -B notes/P017/demo.py
python3 -I -B notes/P017/check.py
~~~

第一条核对三张图和交互数据。第二条显示六个数的排序过程和全部步长。第三条核对文件摘要，运行模拟与有限枚举，对比预期输出，最后应显示 `PASS`。

AI 参与推导、编程和写作。未确认首创性或外部人工同行评审。[引用信息](CITATION.cff) · [许可范围](LICENSE.md)
