# Results

所有文件由 `python link_budget.py` 真实运行产出。

## 级别

- **analytical**：解析模型，无实测、无全波。
- 参数为典型 datasheet 量级；不是特定器件测量。
- 没有手工修改 CSV/JSON。

## 文件

| 文件 | 内容 |
|---|---|
| `sensitivity.csv` | 不同速率下 BER 1e-9 / 1e-12 的接收灵敏度 |
| `ber_vs_pr.csv` | 10 Gb/s 下 BER 随平均接收功率变化 |
| `extinction_penalty.csv` | 有限消光比代价：数值 vs 闭式参考 |
| `dispersion_limit.csv` | DFB/FP-LD/LED 的 B·L 限制 |
| `link_budget_example.json` | 示例链路预算与 2.5/10/25 Gb/s 余量 |
