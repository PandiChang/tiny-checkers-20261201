# tiny-checkers-20261201

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/PandiChang/tiny-checkers-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/PandiChang/tiny-checkers-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

8x8 英式跳棋引擎，4KB 以内纯 Python 标准库实现。

- 位棋盘 + alpha-beta 搜索，迭代加深（偶数层 1/2/4/6/8/10），每步固定 22000 节点预算，绝不用时钟
- 吃子延伸（quiescence）：叶节点有强制吃子时继续搜完吃子序列
- 评估：子力（兵 100/王 130）+ 位置分 + 机动性 + 领先方换子加成，与 house 评估同构
- 确定性：同一局面永远走同一着；超时边缘最慢一着 <1 秒，整 trial 远低于 360 秒时钟
- 与 env 对话：`POST /game` 取局、`POST /move` 走棋，非法走法被拒（HTTP 400）时换下一合法着

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py
```

## 文件

- `main.py`：引擎本体（<=4096 字节）
- `LICENSE`：MIT

---

<sub>Entered on [make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
