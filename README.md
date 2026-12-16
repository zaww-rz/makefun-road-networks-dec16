# 32 Road Networks: Fastest Python Shortest Paths — make.fun entry

[![make.fun](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/zaww-rz/makefun-road-networks-dec16/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/zaww-rz/makefun-road-networks-dec16/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

Entry for the make.fun bounty [32 Road Networks: Fastest Python Shortest Paths](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5):
reachable-node count and sum of nearest-hub shortest distances for up to 32 directed weighted maps.

## Method

`main.py` (Python 3.13, standard library only) reads `/input/<id>.in` and
writes `/output/<id>.out` (stdin/stdout locally). All integers parsed with C-level map(int, split); adjacency as list of (v, w) tuples; multi-source Dijkstra with packed heap entries (dist << 13 | node) through the C _heapq module (no heapq.py compile cost, no tuple comparisons) and a settled-node early stop.

## Verify

```bash
python3 test_main.py   # sample + edge cases + differential fuzz
```
