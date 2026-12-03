# 经济学与统计学方法论附录、真实数据基准与参考文献

本文档记录 CEDS 方案从 v1.0 升级至 v2.0 的方法论审计、2025—2026 年全部实证统计基准来源、经济学与统计学模型清单及核心学术文献索引。

---

## 一、v1.0 $\to$ v2.0 方法论审计与补强清单

| 维度 | v1.0 原有基础 | v2.0 深度补强内容 |
| :--- | :--- | :--- |
| **统计学与分布建模** | 仅有确定性点估计；仅概念性提及 RCT | 1. 基于 2025 统计局均值/中位数反解**对数正态—帕累托混合分布**参数（$\sigma_{\ln}=0.6000$，揭示 $\alpha \to 1$ 幂律发散）<br>2. 通过方差传播给出 2035/2045 年 **P10/P50/P90 概率预测带**，并用马科维茨方差公式证明 $\operatorname{Cov}(wL, D)<0$ 天然对冲<br>3. 引入 **Itô 引理波动率拖累修正**与 **AR(1) 指数平滑滤波器**（方差压缩 82.3%，标准差压缩 58.0%）<br>4. 给出**两阶段整群随机饱和度试验（Cluster-RCT）+ DID + SCM** 完整设计，精确计算含 ICC/DEFF=6.97 的 6 万户追踪面板及 BH-FDR 误差控制<br>5. 补齐 **CUSUM 变点熔断检验**（$\alpha<0.01, \text{ARL}_0>120$ 月）与**经验贝叶斯收缩（James-Stein）**防语料刷榜 |
| **高级经济学证明** | 任务生产函数、Diamond-Mirrlees 效率准则、亨利·乔治地租税、两部门价格弹性 | 1. **Kakwani-Lambert 基尼系数精确分解**（核算 2035 DINA 基尼由 0.560 $\to$ 0.476，2045 可支配收入基尼降至 0.35–0.37）<br>2. **Chamley-Judd 批判与 Straub-Werning（2020）最优资本税修正**（论证 AI 租金下无表决权股权入股的效率最优性）<br>3. **Slutsky 劳动供给分解方程 + 实证弹性校准**（基于国际大样本现金转移元分析反驳“养懒汉”假说）<br>4. **新凯恩斯菲利普斯曲线（NKPC）+ 费雪货币方程联动**（数币智能合约调节流速 $V_t$ 双向锚定 2% CPI）<br>5. **国际税收竞争子博弈精炼纳什均衡不等式**（精确求解 AI-CBAM 边境税下界） |

---

## 二、2025—2026 年中国官方宏观基准参数表

本方案全部算术闭合均锚定以下公开权威统计数据（货币基准：2025 年不变价格）：

| 指标类别 | 具体指标 | 2025—2026 基准数值 | 数据来源 |
| :--- | :--- | :--- | :--- |
| **宏观产出** | 2025 年国内生产总值（GDP） | **140.19 万亿元**（140,1879 亿元，+5.0%） | 国家统计局《2025年国民经济和社会发展统计公报》 |
| **宏观产出** | 2025 年人均 GDP / 居民消费率 | **99,665 元** / 约 **39.9%**（2024—2025区间） | 国家统计局 |
| **居民收入分布** | 全国居民人均可支配收入（均值 / 中位数） | **43,377 元** / **36,231 元** | 国家统计局 |
| **居民收入分布** | 城镇居民人均可支配收入（均值 / 中位数） | **56,502 元** / **51,115 元** | 国家统计局 |
| **居民收入分布** | 农村居民人均可支配收入（均值 / 中位数） | **24,456 元** / **20,711 元** | 国家统计局 |
| **人口结构** | 2025 年末全国总人口 / 自然增长率 | **14.05 亿人**（140,489 万）/ **-2.41‰** | 国家统计局 |
| **人口结构** | 0–15 岁 / 16–59 岁 / 60+ 岁人口 | 2.30 亿 (16.4%) / 8.51 亿 (60.6%) / **3.23 亿 (23.0%)** | 国家统计局 |
| **城乡低保底线** | 全国城市 / 农村最低生活保障平均标准 | **851 元/人/月** / **640 元/人/月** | 民政部 |
| **财税与社保** | 2025 年一般公共预算收入 / 全国税收收入 | **21.60 万亿元** / **17.64 万亿元**（增值税 6.89 万亿、企税 4.13 万亿、个税 1.62 万亿） | 财政部《2025年度财政收支情况》 |
| **财税与社保** | 2025 年三项社保基金总收入 / 总支出 | **9.22 万亿元** / **8.09 万亿元**（基本养老保险累计结余 9.85 万亿） | 人社部《2025年人社事业发展统计公报》 |
| **国有资本家底** | 2025 年末非金融国企 / 国有金融资本权益 | **115.3 万亿元** + **36.9 万亿元** = **152.2 万亿元**（非金融国企年利润 4.04 万亿） | 国务院《2025年度国有资产管理情况综合报告》 |
| **资本市场与数币** | 2025—2026 A 股总市值区间 | **100–128 万亿元**（均值约 115 万亿元） | 沪深交易所公开统计 |
| **能源与算力** | 2025 全社会用电量 / 算力中心用电量 | **10.37 万亿 kWh** / **1,700 亿 kWh**（预计 2030 年达 **8,000 亿 kWh**，占 6%） | 国家能源局 |
| **智能算力增长** | 2026 年预计智能算力规模 / 2025–2030 CAGR | **2,576.5 EFLOPS**（2030 达 10,524.3 EFLOPS）/ **50.3%** | IDC《中国人工智能计算力发展评估报告》 |

---

## 三、核心学术与理论文献索引

1. **Acemoglu, D., & Restrepo, P. (2018).** *The Race between Man and Machine: Implications of Technology for Growth, Factor Shares, and Employment.* American Economic Review, 108(6), 1488–1542.
2. **Diamond, P. A., & Mirrlees, J. A. (1971).** *Optimal Taxation and Public Production I: Production Efficiency.* American Economic Review, 61(1), 8–27.
3. **Straub, L., & Werning, I. (2020).** *Positive Long-Run Capital Taxation: Chamley-Judd Revisited.* American Economic Review, 110(1), 86–119.
4. **Korinek, A., & Stiglitz, J. E. (2021).** *Artificial Intelligence, Globalization, and Strategies for Economic Development.* NBER Working Paper No. 28453.
5. **Kakwani, N. C. (1977).** *Measurement of Tax Progressivity: An International Comparison.* Economic Journal, 87(345), 71–80.
6. **Piketty, T., Saez, E., & Zucman, G. (2018).** *Distributional National Accounts: Methods and Estimates for the United States.* Quarterly Journal of Economics, 133(2), 553–609.
7. **Marinescu, I. (2018).** *No Strings Attached: The Behavioral Effects of U.S. Unconditional Cash Transfer Programs.* NBER Working Paper No. 24337.
8. **Hoynes, H., & Rothstein, J. (2019).** *Universal Basic Income in the United States and Advanced Countries.* Annual Review of Economics, 11, 929–958.
9. **Egger, D., Haushofer, J., Miguel, E., Niehaus, P., & Walker, M. (2022).** *General Equilibrium Effects of Cash Transfers: Experimental Evidence from Kenya.* Econometrica, 90(6), 2603–2643.
10. **Shumailov, I., Shumaylov, Z., Zhao, Y., Papernot, N., Anderson, R., & Gal, Y. (2024).** *AI models collapse when trained on recursively generated data.* Nature, 631, 755–759.
11. **Buterin, V., Hitzig, Z., & Weyl, E. G. (2019).** *A Flexible Design for Funding Public Goods.* Management Science, 65(11), 5171–5187.
12. **Park, S. M., Georgiev, K., Ilyas, A., Leclerc, G., & Madry, A. (2023).** *TRAK: Attributing Model Behavior at Scale.* ICML 2023.
13. **Deci, E. L., & Ryan, R. M. (2000).** *The "What" and "Why" of Goal Pursuits: Human Needs and the Self-Determination of Behavior.* Psychological Inquiry, 11(4), 227–268.
14. **冯骥（Yocar）(2026年11月27日).** 《后AI时代最重要的问题》. 个人微信公众号“冯骥Yocar”.
