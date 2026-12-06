# 技术报告：IM/DD OOK 光链路预算与 BER

- **范围**：IM/DD OOK 光链路预算与 BER 的解析模型。
- **模型级别**：解析级（`analytical`）；无全波仿真、无实测。
- **复现**：`python link_budget.py` → `results/`；`python -m pytest -q`。

---

## 1. 模型

### 1.1 OOK 平均功率与消光比

设平均接收功率 `P_avg`，消光比 `r = P1/P0`（线性）：

\[
P_1=\frac{2P_{\mathrm{avg}}r}{r+1},\qquad
P_0=\frac{2P_{\mathrm{avg}}}{r+1}
\]

光电流：

\[
I_1=R P_1+I_{\mathrm{dark}},\qquad
I_0=R P_0+I_{\mathrm{dark}}
\]

其中 `R` 为响应度，`I_dark` 为暗电流。

### 1.2 噪声与 BER

噪声带宽 `B = 0.7 R_b`。散粒噪声方差 `2qIB`，热噪声方差 `4kTB F/R_L`：

\[
\sigma_1=\sqrt{2qI_1B+\frac{4kTB}{R_L}F},\qquad
\sigma_0=\sqrt{2qI_0B+\frac{4kTB}{R_L}F}
\]

\[
Q=\frac{I_1-I_0}{\sigma_1+\sigma_0},\qquad
\mathrm{BER}=\frac{1}{2}\operatorname{erfc}\left(\frac{Q}{\sqrt{2}}\right)
\]

### 1.3 灵敏度与消光比代价

- 灵敏度：对 `P_avg` 在 `[-70, 10] dBm` 内二分 80 次，使 BER 达到目标值（1e-9 / 1e-12）。
- 数值消光比代价：`sensitivity(r) - sensitivity(60 dB)`。
- 热噪声极限闭式参考：`10 log10((r+1)/(r-1))`。

### 1.4 色散 B·L 限制

光源谱宽 `σ_λ`、色散系数 `D`：

\[
B\cdot L\le\frac{1}{4|D|\sigma_\lambda}
\]

代码单位：`D` 为 ps/(nm·km)，`σ_λ` 为 nm，输出 Gb/s·km。

---

## 2. 结果

### 2.1 灵敏度

| R_b (Gb/s) | 灵敏度 @ BER 1e-9 (dBm) |
|---:|---:|
| 2.5 | −23.56 |
| 10 | −20.54 |
| 25 | −18.53 |

### 2.2 示例链路

0 dBm 发射 − 8 dB 光纤（40 km × 0.2 dB/km）− 1 dB 连接器 − 0.4 dB 熔接 − 3 dB 余量 = **−12.4 dBm** 接收；相对 10 Gb/s 灵敏度余量 **8.14 dB**。

### 2.3 消光比代价（10 Gb/s，r = 6 dB）

- 数值：**2.248 dB**
- 闭式参考：**2.230 dB**

### 2.4 色散 B·L 限制（D = 17 ps/(nm·km)）

| 光源 | σ_λ (nm) | B·L (Gb/s·km) |
|---|---:|---:|
| DFB | 0.1 | 147.06 |
| FP-LD | 1.0 | 14.71 |
| LED | 3.0 | 4.90 |

---

## 3. 验证

`test_link_budget.py`（6 项）：

- BER 随接收功率单调下降；
- 二分灵敏度确实命中目标 BER；
- 消光比代价在 60 dB 时趋近 0，且随消光比变差而增大；
- 数值代价与闭式参考在 0.35 dB 内；
- 色散限制量级正确；
- 其他边界/一致性检查。

CI（`.github/workflows/ci.yml`）运行 Ruff、`link_budget.py` 和 pytest，并上传 `results/`。

---

## 4. 局限

1. 接收机噪声受限的高斯近似；没有 ISI、chirp、APD 过剩噪声、光纤非线性。
2. 参数为典型 datasheet 量级，不是特定器件实测。
3. 色散模型只考虑光源谱宽，不含调制啁啾和光纤 PMD。
4. 没有硬件/全波验证；所有结果标注 `analytical`。
5. 不得把本仓库数字写成实测数据。

---

## 5. 参考

1. G. P. Agrawal, *Fiber-Optic Communication Systems*, 4th ed., Wiley, 2010.
2. G. Keiser, *Optical Fiber Communications*, 5th ed., McGraw-Hill, 2013.
