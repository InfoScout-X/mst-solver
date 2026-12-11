[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/InfoScout-X/mst-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/InfoScout-X/mst-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

# Minimum Spanning Tree Blitz: Fastest Solver

- 比赛：Minimum Spanning Tree Blitz: Fastest Solver Wins
- slug：`u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa`
- 奖金：$2（前 10 名分）
- 截止：2026-12-16 09:00（北京时间）
- 入口：`main.py`（Python 3.13，标准库；本赛按 CPU 时间排名）

## 解法思路

程序从 `/input/<id>.in` 读取数据（第一行是 n m，之后 m 行各为 u v w），再把结果写入 `/output/<id>.out`（MST 总权值，不连通时写 `-1`）。

- 采用 Kruskal 算法配合并查集：先把边按权重排好序，再逐条尝试并入，直到凑满 n−1 条为止。
- 速度优化：先用 `bytes.split()` 读完整文件，再经 `map(int, …)` 一次性解析；把边存成 `(w, u, v)` 元组列表后排序；并查集用路径减半的迭代查找加按大小合并，既无递归，也省掉了函数调用开销。
- 依托 Python 的任意精度整数，权值到 2^62−1、总和超过 2^63 照样精确；自环、多重边、等权边、零权边均按规则处理（自环会被自动跳过）。
- 本地实测（Python 3.12）：7 个公开用例全过，p1-practice（17600 点、50600 边）0.19 秒；另测 7 组边界（5 万点 15 万边大稀疏图 0.42 秒、稠密等权图、不连通、环+多重边+2^62 级权值、单点、全零权、5 万点星图）全部与独立参考实现一致，远低于 1.05–1.28 秒单测上限。
