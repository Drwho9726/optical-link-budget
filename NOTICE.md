# 第三方组件与文献说明

本仓库自有代码以 [MIT + NO CLAUDE License (MITNC-1.0)](LICENSE)（`LicenseRef-MITNC-1.0`）发布。以下组件不随仓库打包，由用户安装。

## 运行依赖

| 组件 | 用途 | 许可证 | 链接 |
|---|---|---|---|
| NumPy | 参数扫描与数组运算 | BSD-3-Clause | https://numpy.org/ |
| pytest | 单元测试 | MIT | https://pytest.org/ |
| Ruff | 静态检查 | MIT | https://docs.astral.sh/ruff/ |

## 公式与文献

代码为独立实现，未复制第三方源码。模型来自标准光通信教材：

- G. P. Agrawal, *Fiber-Optic Communication Systems*, 4th ed., Wiley, 2010.
- G. Keiser, *Optical Fiber Communications*, 5th ed., McGraw-Hill, 2013.

## 数据

- 不含实测数据、硬件日志、个人数据或第三方受限数据。
- 所有结果由 `link_budget.py` 解析计算得到，标注 `analytical`。

## 商标

文中出现的产品与机构名称仅用于技术说明，商标归各自权利人所有。本项目与任何厂商无关联。
