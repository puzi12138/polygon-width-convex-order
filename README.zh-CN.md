# 随机宽度的多边形凸序极值

[English](README.md)

本仓库给出固定周长下，均匀随机方向投影宽度对所有凸损失同时最小化形状的边数分类。

设凸多边形有 $`n\ge3`$ 个真正顶点。共同最优形存在，当且仅当 $`n`$ 有大于 $`1`$ 的奇因子。存在时，共同最优形恰为 Reinhardt 多边形。对二的幂边数，变分论证迫使假想的共同最优形的差体是正 $`2n`$ 边形，单位根闭合条件排除这种形状。

主要证明见[英文](proofs/polygon-width-powers-of-two.md)和[中文](proofs/polygon-width-powers-of-two.zh-CN.md)。此前的凸序下界与等号刻画收录在[英文](proofs/polygon-width-convex-order.md)和[中文](proofs/polygon-width-convex-order.zh-CN.md)。另有一个[十六边形端点目标的精确分离证书](proofs/hexadecagon-endpoint-certificate.zh-CN.md)，附整数算术核验程序[verify-hexadecagon-endpoints.py](code/verify-hexadecagon-endpoints.py)。

## 复核

~~~
python -S -B code/verify-hexadecagon-endpoints.py
~~~

只有全部有理不等式与 $`2^{15}`$ 个符号序列均通过时，程序才会打印最小取整平方和 `smallest rounded squared sign sum = 6854048500`。
