# 三张能逐边核对的正则二部图

Suvun · G001–G003 · Three regular bipartite graphs · v0.2.0

[中文导读](guide.zh-CN.md) · [English walkthrough](guide.md) · [交互图 / Offline explorer](explore.html)

![G001 距离分层 / G001 distance layers](layers.png)

橙色路径每层占一个点，顶部数字已把它算进去。下载本目录的 explore.html 后用浏览器打开，可以离线切换三张图、起点、最远点和语言。

The highlighted path contributes one vertex to each layer count. Download explore.html and open it locally to change graphs, endpoints and language. No server or dependencies are required.

如果每个顶点只能接 3 条边，任意两点之间又至多走 8 步，能容纳多少个顶点？第一张图给出一个具体答案，至少 260 个。下面三例均为连通简单二部图，给出相应参数下的可行下界。没有最优性或纪录主张。

| 边表 / Edge list | 顶点 / Vertices | 边 / Edges | 度 / Degree | 直径 / Diameter |
|---|---:|---:|---:|---:|
| [G001](G001/edges.txt) | 260 | 390 | 3 | 8 |
| [G002](G002/edges.txt) | 162 | 324 | 4 | 5 |
| [G003](G003/edges.txt) | 344 | 860 | 5 | 5 |

每行是两个从 0 开始编号的端点，代表一条无向边。先用“顶点数 × 度数 ÷ 2”核对边数。验证程序排查自环、重边、越界与度数问题，再从每个点做广度优先搜索，核对连通性、距离奇偶性和所有最短距离中的最大值。

## 离线验证 / Offline verification

在本目录用 Python 3.9 或更新版本运行，无需安装依赖。第一行检查全部文件和三张图，第二行展示怎样只检查一张图。

~~~sh
python3 -I -B check.py
python3 -I -B G001/verify.py G001/edges.txt
~~~

Each row in an edge list gives the zero-based endpoints of one undirected edge. The three examples give lower bounds for the bipartite degree–diameter problem. The first command checks the file manifest and runs all three verifiers using only the Python standard library. The second checks a single graph. Each verifier checks simplicity and regularity, then runs breadth-first search from every vertex to check connectivity, distance parity across edges and the exact diameter.

AI 参与构造和验证。未确认外部同行评审或首创性。复现有差异时，请记录编号、边表摘要和报错信息。

AI tools helped construct and verify these examples. No external peer review, priority, optimality or record is claimed. When reporting a discrepancy, include the graph ID, edge list digest and error message.
