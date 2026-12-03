import os
import shutil
import subprocess

HTML_CONTENT = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<title>后AI时代“人本红利与文明韧性”自适应操作系统（HACS 2027–2045）</title>
<style>
  @page {
    size: A4;
    margin: 14mm 14mm 15mm 14mm;
    @bottom-left {
      content: "HACS 2027–2045  |  后AI时代“人本红利与文明韧性”自适应操作系统";
      font-family: "Microsoft YaHei", sans-serif;
      font-size: 7.5pt;
      color: #64748B;
    }
    @bottom-right {
      content: "第 " counter(page) " 页 / 共 " counter(pages) " 页";
      font-family: "Microsoft YaHei", sans-serif;
      font-size: 7.5pt;
      color: #64748B;
    }
  }
  @page :first {
    margin: 0 0 11mm 0;
    @bottom-left { content: none; }
    @bottom-right { content: none; }
  }

  * {
    box-sizing: border-box;
    -webkit-print-color-adjust: exact !important;
    print-color-adjust: exact !important;
  }

  body {
    margin: 0;
    padding: 0;
    font-family: "Microsoft YaHei", "DengXian", sans-serif;
    font-size: 8.9pt;
    line-height: 1.56;
    color: #1E293B;
    background: #FFFFFF;
    font-variant-numeric: tabular-nums;
  }

  /* Cover Section */
  .cover-banner {
    background: linear-gradient(135deg, #0B1F3A 0%, #143A66 58%, #0E5A6A 100%);
    color: #FFFFFF;
    padding: 16mm 15mm 11mm 15mm;
    position: relative;
    overflow: hidden;
  }
  .cover-banner::after {
    content: "";
    position: absolute;
    right: -20mm;
    top: -16mm;
    width: 86mm;
    height: 86mm;
    border-radius: 50%;
    background: radial-gradient(circle, rgba(56,189,248,0.18) 0%, rgba(14,124,123,0.0) 70%);
  }
  .cover-kicker {
    display: inline-block;
    font-size: 7.6pt;
    font-weight: 700;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    color: #7DD3FC;
    background: rgba(255,255,255,0.10);
    border: 1px solid rgba(125,211,252,0.35);
    padding: 2.5px 9px;
    border-radius: 999px;
    margin-bottom: 7px;
  }
  .cover-title {
    font-size: 19pt;
    font-weight: 800;
    line-height: 1.25;
    margin: 4px 0 6px 0;
    letter-spacing: 0.2px;
  }
  .cover-subtitle {
    font-size: 10pt;
    font-weight: 400;
    color: #E2E8F0;
    margin: 0 0 10px 0;
    line-height: 1.45;
  }
  .cover-meta {
    display: flex;
    flex-wrap: wrap;
    gap: 12px;
    font-size: 7.6pt;
    color: #CBD5E1;
    border-top: 1px solid rgba(255,255,255,0.18);
    padding-top: 7px;
  }
  .cover-meta span strong {
    color: #FFFFFF;
  }

  .cover-body {
    padding: 6mm 14mm 0 14mm;
  }

  .kpi-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 8px;
    margin: 0 0 5mm 0;
  }
  .kpi-card {
    background: #F8FAFC;
    border: 1px solid #CBD5E1;
    border-top: 3px solid #143A66;
    border-radius: 6px;
    padding: 7px 9px;
  }
  .kpi-card.teal { border-top-color: #0E7C7B; }
  .kpi-card.amber { border-top-color: #B45309; }
  .kpi-card.indigo { border-top-color: #3730A3; }
  .kpi-label {
    font-size: 7.2pt;
    color: #475569;
    font-weight: 600;
    margin-bottom: 2px;
  }
  .kpi-value {
    font-size: 13pt;
    font-weight: 800;
    color: #0F2744;
    line-height: 1.2;
  }
  .kpi-card.teal .kpi-value { color: #0F766E; }
  .kpi-card.amber .kpi-value { color: #B45309; }
  .kpi-card.indigo .kpi-value { color: #312E81; }
  .kpi-sub {
    font-size: 7pt;
    color: #64748B;
    margin-top: 2px;
    line-height: 1.32;
  }

  /* Headings */
  h1 {
    font-size: 13.2pt;
    font-weight: 800;
    color: #0F2744;
    border-bottom: 2px solid #0F2744;
    padding-bottom: 3px;
    margin: 4px 0 8px 0;
    break-after: avoid;
    page-break-after: avoid;
  }
  .sec-num {
    display: inline-block;
    background: #0F2744;
    color: #FFFFFF;
    font-size: 8.2pt;
    font-weight: 700;
    padding: 1px 7px;
    border-radius: 3px;
    margin-right: 7px;
    vertical-align: 1px;
  }
  h2 {
    font-size: 10.4pt;
    font-weight: 700;
    color: #143A66;
    margin: 10px 0 5px 0;
    border-left: 3.5px solid #0E7C7B;
    padding-left: 8px;
    break-after: avoid;
    page-break-after: avoid;
  }
  h3 {
    font-size: 9.4pt;
    font-weight: 700;
    color: #1E293B;
    margin: 8px 0 4px 0;
    break-after: avoid;
    page-break-after: avoid;
  }

  p {
    margin: 0 0 5px 0;
    text-align: justify;
  }
  ul, ol {
    margin: 2px 0 6px 0;
    padding-left: 17px;
  }
  li {
    margin-bottom: 3px;
  }

  /* Callouts */
  .callout {
    background: #F8FAFC;
    border: 1px solid #CBD5E1;
    border-left: 4px solid #1D5B8C;
    border-radius: 5px;
    padding: 7px 10px;
    margin: 6px 0 8px 0;
    break-inside: avoid;
  }
  .callout.teal {
    background: #F0FDFA;
    border-color: #99F6E4;
    border-left-color: #0E7C7B;
  }
  .callout.amber {
    background: #FFFBEB;
    border-color: #FDE68A;
    border-left-color: #B45309;
  }
  .callout-title {
    font-size: 8.6pt;
    font-weight: 700;
    color: #0F2744;
    margin-bottom: 3px;
  }
  .callout.teal .callout-title { color: #115E59; }
  .callout.amber .callout-title { color: #92400E; }

  /* Iron Rules Grid */
  .rules-grid {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 7px;
    margin: 5px 0 6px 0;
    break-inside: avoid;
  }
  .rule-box {
    background: #F8FAFC;
    border: 1px solid #CBD5E1;
    border-radius: 5px;
    padding: 6.5px 9px;
    font-size: 8.4pt;
    line-height: 1.48;
  }
  .rule-tag {
    display: inline-block;
    font-size: 7.2pt;
    font-weight: 700;
    color: #FFFFFF;
    background: #143A66;
    padding: 1px 6px;
    border-radius: 3px;
    margin-bottom: 3px;
  }
  .rule-box strong {
    color: #0F2744;
  }

  /* Tables */
  table {
    width: 100%;
    border-collapse: collapse;
    margin: 5px 0 9px 0;
    font-size: 7.95pt;
    line-height: 1.42;
  }
  thead {
    display: table-header-group;
  }
  tr {
    break-inside: avoid;
    page-break-inside: avoid;
  }
  th {
    background: #0F2744;
    color: #FFFFFF;
    font-weight: 700;
    text-align: left;
    padding: 5.5px 6.5px;
    border: 1px solid #0F2744;
  }
  th.c, td.c { text-align: center; }
  th.r, td.r { text-align: right; }
  td {
    padding: 5px 6.5px;
    border: 1px solid #CBD5E1;
    vertical-align: top;
  }
  tbody tr:nth-child(even) td {
    background: #F8FAFC;
  }
  tr.highlight-row td {
    background: #EFF6FF !important;
    font-weight: 700;
    color: #0F2744;
  }
  tr.sub-row td {
    background: #F0FDFA !important;
    color: #115E59;
  }
  tr.total-row td {
    background: #E2E8F0 !important;
    font-weight: 800;
    color: #0F2744;
    border-top: 1.5px solid #0F2744;
  }

  /* Equations */
  .eq-box {
    background: #F8FAFC;
    border: 1px solid #E2E8F0;
    border-radius: 5px;
    padding: 6px 10px;
    margin: 5px 0 7px 0;
    text-align: center;
    break-inside: avoid;
  }
  math {
    font-family: "Cambria Math", "Times New Roman", serif;
    font-size: 9.8pt;
    color: #0F172A;
  }
  .eq-note {
    font-size: 7.6pt;
    color: #475569;
    margin-top: 3px;
  }

  /* Figures */
  .fig-box {
    border: 1px solid #CBD5E1;
    border-radius: 6px;
    padding: 7px 9px 6px 9px;
    margin: 6px 0 9px 0;
    background: #FFFFFF;
    break-inside: avoid;
    page-break-inside: avoid;
  }
  .fig-title {
    font-size: 8.5pt;
    font-weight: 700;
    color: #0F2744;
    margin-bottom: 4px;
    text-align: center;
  }
  .fig-caption {
    font-size: 7.3pt;
    color: #64748B;
    margin-top: 4px;
    text-align: center;
  }

  /* Badges */
  .badge {
    display: inline-block;
    font-size: 7pt;
    font-weight: 700;
    padding: 1px 5px;
    border-radius: 3px;
    vertical-align: 1px;
  }
  .badge-keep { background: #CCFBF1; color: #0F766E; }

  .page-break {
    page-break-before: always;
    break-before: page;
  }

  .two-col {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 9px;
    margin: 5px 0 7px 0;
    break-inside: avoid;
  }
  .mini-card {
    border: 1px solid #CBD5E1;
    border-radius: 5px;
    padding: 7px 9px;
    background: #F8FAFC;
  }
  .mini-card h4 {
    margin: 0 0 4px 0;
    font-size: 8.6pt;
    color: #0F2744;
    border-bottom: 1px solid #CBD5E1;
    padding-bottom: 2.5px;
  }
  .small-muted {
    font-size: 7.4pt;
    color: #475569;
  }
  code {
    font-family: Consolas, "Courier New", monospace;
    font-size: 8pt;
    background: #F1F5F9;
    padding: 0 3px;
    border-radius: 3px;
    color: #0F2744;
  }
</style>
</head>
<body>

<!-- ==================== PAGE 1: COVER + EXEC SUMMARY + IRON RULES ==================== -->
<div class="cover-banner">
  <div class="cover-kicker">Post-AI Policy &amp; Scientific Blueprint · 2027–2045</div>
  <div class="cover-title">后AI时代“人本红利与文明韧性”自适应操作系统（HACS）</div>
  <div class="cover-subtitle">回应冯骥《后AI时代最重要的问题》的全新科学推演、全口径财税闭合精算与分阶段落地方案<br>（含对两份既有方案的真实性核查、数理逻辑审计与重构说明）</div>
  <div class="cover-meta">
    <span><strong>核心方法：</strong>宏微观经济学 × 计量统计推断 × 存量-流量财政闭合</span>
    <span><strong>数据锚点：</strong>2025–2026 国家统计局 / 财政部 / 人社部 / 能源局 / IEA 真实基准</span>
    <span><strong>计价口径：</strong>2025 年不变价格 · 零重复记账</span>
  </div>
</div>

<div class="cover-body">
  <div class="kpi-grid">
    <div class="kpi-card">
      <div class="kpi-label">L3 净新增文明红利池（S1 基准）</div>
      <div class="kpi-value">33.50 万亿/年</div>
      <div class="kpi-sub">占 2045 GDP 10.40%（已全额先扣 9.50 万亿社保税基平移专户）</div>
    </div>
    <div class="kpi-card teal">
      <div class="kpi-label">L3 三口之家无条件体面兜底</div>
      <div class="kpi-value">5,232 元/月</div>
      <div class="kpi-sub">单人 1,938 元/月（2025 价）；计入 AI 保守降价折合 6,300–6,800 元</div>
    </div>
    <div class="kpi-card indigo">
      <div class="kpi-label">S2 强 AGI 奇点自动扩容</div>
      <div class="kpi-value">9,054 元/月</div>
      <div class="kpi-sub">三口之家（单人 3,354 元/月）；若冯骥落空（S0）自动休眠 &lt;1% GDP</div>
    </div>
    <div class="kpi-card amber">
      <div class="kpi-label">扩展可支配收入基尼系数</div>
      <div class="kpi-value">0.39 – 0.41</div>
      <div class="kpi-sub">强 AGI 下压降至 0.36–0.38；分红波动经 AR(1) 滤波压降 58%</div>
    </div>
  </div>

  <div class="callout teal">
    <div class="callout-title">执行摘要：为何需要全新的 HACS 综合方案？</div>
    <p>2026 年 11 月 27 日，冯骥在《后AI时代最重要的问题》中直指文明级相变：<strong>智力首次脱离肉身异化为可按电费批发的资本要素</strong>，传统“优绩主义契约”与劳动议价权面临根基动摇。此前两份代表性回应方案——<strong>方案 A（<code>post_ai_plan.md</code>）</strong>与<strong>方案 B（<code>post_ai_civilization_blueprint.md</code> / CEDS）</strong>——虽各有亮点，但在严格审计下均存在致命硬伤：方案 A 遗漏了劳动份额萎缩造成的存量社保/个税大缺口、未做分项财源精算且忽视 Brown 税在高 CapEx 期的负税收陷阱；方案 B 表面参数精密，实则隐藏了<strong>减雇主社保却把新税全额算入新红利池的严重重复记账、国资基金 5 年滚至 135 万亿的数学不自洽、420 万亿 GDP 虚高注水</strong>，并遗漏了“AI 寄生/人类回退”防线与“若预测失误如何止损”机制。</p>
    <p style="margin-bottom:0;"><strong>HACS（Human-Centric Adaptive Civilization System）</strong>全面吸纳两方案的黄金组件、彻底剔除工程幻想与会计漏洞，以<strong>“双账本严禁重复记账 + 高频统计状态触发 + ACE 超额租金与风口认股权证 + 四轨反通胀与防作弊尊严生态 + 关键基建人类回退红线”</strong>构建出一套经得起财政预算司、宏观经济学家与一线工程审计三重拷问的完整落地方案。</p>
  </div>

  <h2>四条不可违背的制度设计铁律（HACS Constitutional Rules）</h2>
  <div class="rules-grid">
    <div class="rule-box">
      <div class="rule-tag">铁律一 · 会计闭合</div>
      <div><strong>双账本严格分账，严禁重复记账。</strong>凡下调雇主社保费率消除“雇人受罚”，必须先由账本一全额补足存量养老/医保缺口，唯有净增量方可进入账本二文明红利池。</div>
    </div>
    <div class="rule-box">
      <div class="rule-tag">铁律二 · 状态触发</div>
      <div><strong>以统计变点为开关，而非死板日历。</strong>用金税四期高频代理指标 + CUSUM 变点检测决定档位切换：若 AI 未摧毁就业（S0），系统自动休眠、成本低于 1% GDP。</div>
    </div>
    <div class="rule-box">
      <div class="rule-tag">铁律三 · 激励相容</div>
      <div><strong>反套利与开放经济防外逃。</strong>废除掠夺式年股权摊薄、不可计算的 TRAK 归因与易刷单时间银行，改用目的地税制、利润触发式认股权证、RAG 实用版税与机构化照护。</div>
    </div>
    <div class="rule-box">
      <div class="rule-tag">铁律四 · 文明底牌</div>
      <div><strong>保留人类物理“拔插头权”。</strong>强制电网、支付、医疗、交通、粮食五大关键基建通过年度“70% 服务 / 30 天无前沿 AI 离线回退”审计，物理破解“AI 寄生锁死”。</div>
    </div>
  </div>
</div>

<!-- ==================== PAGE 2: CHAPTER 1 AUDIT & 2025 BASELINE ==================== -->
<div class="page-break"></div>

<h1><span class="sec-num">第一章</span>真实基线锚点与既有两份方案的客观审计</h1>

<div class="callout">
  <div class="callout-title">2025 年中国官方真实统计基线锚点（经逐项核验，作为全部推演硬起点）</div>
  <p style="margin-bottom:0;"><strong>宏观与人口：</strong>2025 年 GDP <strong>140.19 万亿元</strong>（+5.0%）；总人口 <strong>14.05 亿</strong>（自然增长率 <strong>−2.41‰</strong>），60 岁及以上人口 <strong>3.23 亿</strong>（23.0%），常住城镇化率 <strong>67.9%</strong>；劳动报酬占 GDP 约 <strong>52.0%</strong>，居民消费率约 <strong>39.9%</strong>。<br>
  <strong>收入与民生：</strong>全国人均可支配收入均值 <strong>43,377 元</strong> / 中位数 <strong>36,231 元</strong>（城镇 56,502 / 51,115 元，农村 24,456 / 20,711 元），官方基尼约 <strong>0.462–0.465</strong>；城镇低保 <strong>851 元/月</strong>、农村低保 <strong>640 元/月</strong>（城乡人口加权全国平均 <strong>783 元/月 = 9,400 元/年</strong>）。<br>
  <strong>财政与国资：</strong>一般公共预算收入 <strong>21.60 万亿</strong>（税收 17.64 万亿）、支出 <strong>28.74 万亿</strong>；三项社保基金总收入 <strong>9.22 万亿</strong>；全国国有企业净资产权益 <strong>152.2 万亿</strong>（非金融 115.3 万亿 + 金融 36.9 万亿），但非金融国企利润总额仅 <strong>4.04 万亿</strong>、国有资本经营预算收入仅 <strong>0.855 万亿</strong>（8,547 亿元）。</p>
</div>

<p>对照上述真实基线与原文献代码，对方案 A（<code>post_ai_plan.md</code>）与方案 B（<code>post_ai_civilization_blueprint.md</code>）的真实性、数理合理性与可落地性逐项审计如下：</p>

<table>
  <thead>
    <tr>
      <th style="width:15%;">评估维度</th>
      <th style="width:42.5%;">方案 A（<code>post_ai_plan.md</code>）客观诊断</th>
      <th style="width:42.5%;">方案 B（<code>post_ai_civilization_blueprint.md</code>）客观诊断</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>真实性与基准</strong><br><span class="small-muted">A: 8.5 / 10<br>B: 8.0 / 10</span></td>
      <td>宏观基准为近似整数（如中国低保约 9,000 元/年），但文献、美国 2025 Intel 9.9% 补贴转股、IEA 945 TWh、OpenResearch 减工时 1.3h 等事实真实，且测算脚本完全开源可复现。</td>
      <td>2025 中国统计公报数据极其精准（GDP 140.19 万亿、收入均值/中位数、社保 9.22 万亿、能源局 8,000 亿度算力用电等均属实），但<strong>刻意回避了国企利润仅 4.04 万亿、上缴仅 0.855 万亿的反证事实</strong>。</td>
    </tr>
    <tr>
      <td><strong>经济与数理合理性</strong><br><span class="small-muted">A: 8.0 / 10<br>B: 6.0 / 10</span></td>
      <td>① 忽视劳动份额骤降引发的存量社保/个税塌方（3%–5% GDP 缺口）；<br>② Brown 现金流税在 AI 高 CapEx 建设期触发<strong>负税收陷阱</strong>；<br>③ 开源脚本将局部 DWL 近似公式与等弹性税收混用，把 τ=0.7 时 DWL/税收高估近一倍（精确积分实为 20.1%，非 39.4%）；<br>④ 合成人口基尼仅 0.342，低估真实贫富悬殊；蒙特卡洛未计变量间相关性。</td>
      <td>① <strong>致命会计黑洞</strong>：雇主社保费率砍至 0%–4% 制造 4–6 万亿/年窟窿，却把 AVAC 全部收入计入新增红利池；<br>② <strong>国资复利不自洽</strong>：NCEF 从 55 万亿 5 年滚至 135 万亿需年注 14.3 万亿新股（要求被税企业总市值 713 万亿，数学不可能）；<br>③ 2045 GDP 设为 420 万亿（年均 5.6%）人为吹大红利 30%–60%，且误把工业品降价套用到全部消费篮子；<br>④ T2 消费率漏扣资本家消费下降（实为 39.5% 非 40.9%）；T3 基尼公式混用非平分 HVP 与实物 UBS。</td>
    </tr>
    <tr>
      <td><strong>工程与政治可落地性</strong><br><span class="small-muted">A: 6.5 / 10<br>B: 5.5 / 10</span></td>
      <td>① 每年强制增发 1%–2% 股权对 P/E=25–30 民企等价于 <strong>40%–60% 额外净利润税</strong>；<br>② 全球 1% GDP（$1.1 万亿/年）跨国现金转移缺乏地缘现实性；<br>③ 中国资金流量表劳动份额滞后 1.5–2 年，无法直接跑季度 CUSUM；<br>④ 纯现金 UBI 缺乏供给侧 UBS 锁死，易遭核心城市房租吞噬。</td>
      <td>① 预训练全网 TRAK+Shapley 归因算力差 6–9 个数量级，<strong>工程不可计算</strong>；<br>② 限期数币禁炒房违背<strong>货币可替代性</strong>并催生折价黑市；<br>③ 开放经济博弈漏算全球市场 <i>R</i><sub>global</sub>，强制摊薄全球股权会诱发初创企业出海注册；<br>④ 8.4 万亿时间银行与原始二次方资助易遭亲友互刷与微信群共谋套利；<br>⑤ 街道级 RCT 测本地 CPI 违反封闭市场假设（社区内 <i>ρ</i><sub>ICC</sub> → 1）；且遗漏“AI 寄生/人类回退”与工时缓冲。</td>
    </tr>
    <tr>
      <td><strong>核心精华留用</strong></td>
      <td><span class="badge badge-keep">留用</span> 自动触发公式（错了零成本）、CUSUM+贝叶斯 4 年证伪、工资保险+短时工作+工时指数化、关键基建 70%/30 天人类回退、鲍莫尔成本病、杰文斯悖论。</td>
      <td><span class="badge badge-keep">留用</span> 2025 中国精准基线、UBS+UBD 反房东收割双轨、消除雇人社保税楔、AR(1) 主权平准平滑、老龄照护与闲置办公楼改造第三空间。</td>
    </tr>
  </tbody>
</table>

<div class="callout amber">
  <div class="callout-title">两方案的唯一黄金共识：为何算力电费税绝不能做主财源？</div>
  <p style="margin-bottom:0;">尽管 IEA（全球 2030 年 945 TWh）与国家能源局（中国 2030 年 8,000 亿 kWh）口径不同，两份方案殊途同归地证明了同一铁律：用 1 美元算力电费替代 50 美元人类脑力劳动时，<strong>98% 的价值留存在“价值价差（经济租金）”而非电费成本中</strong>。对算力用电征重税不仅违背 Diamond-Mirrlees 生产效率定理，且全口径仅筹资 GDP 的 0.1%–0.2%，因此算力费只能作为安全规制刹车，主财源必须锚定<strong>超额经济租金、垄断瓶颈与资本股权</strong>。</p>
</div>

<!-- ==================== PAGE 3: CHAPTER 2 ARCHITECTURE + SEC 3.1 ==================== -->
<div class="page-break"></div>

<h1><span class="sec-num">第二章</span>HACS 总体架构：六大支柱与双账本闭环</h1>
<p>针对冯骥提出的七大命题（脑力无高地、时钟加速、智力资本化、AI 寄生锁死、“i型分化”、去优绩主义、文明原始股），遵循丁伯根法则（多目标须配多工具），HACS 构建了<strong>“监测触发—双账本财源—主权平准—四轨交付—反寄生韧性—全球公共品”</strong>六位一体自适应操作系统。</p>

<div class="fig-box">
  <div class="fig-title">图 1：HACS（后AI时代人本红利与文明韧性自适应操作系统）总体闭环架构</div>
  <svg viewBox="0 0 820 378" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:'Microsoft YaHei',sans-serif;">
    <defs>
      <marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#475569"/>
      </marker>
      <marker id="arrTeal" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#0E7C7B"/>
      </marker>
    </defs>

    <!-- Layer 0: Trigger Top Bar -->
    <rect x="14" y="6" width="792" height="50" rx="7" fill="#0F2744"/>
    <text x="410" y="25" fill="#7DD3FC" font-size="10.5" font-weight="700" text-anchor="middle">神经中枢：高频复合位移监测（SDCI）与状态触发引擎</text>
    <text x="410" y="44" fill="#E2E8F0" font-size="9" text-anchor="middle">金税四期月度工资/增加值代理指标 + 社保就业流 + 贝叶斯 4 年新任务证伪  ▶  CUSUM 变点检测自动切换 L0 / L1 / L2 / L3</text>

    <line x1="205" y1="56" x2="205" y2="78" stroke="#475569" stroke-width="1.6" marker-end="url(#arr)"/>
    <line x1="595" y1="56" x2="595" y2="78" stroke="#475569" stroke-width="1.6" marker-end="url(#arr)"/>

    <!-- Layer 1: Dual Accounts -->
    <rect x="14" y="80" width="382" height="94" rx="7" fill="#FFFBEB" stroke="#D97706" stroke-width="1.5"/>
    <rect x="14" y="80" width="382" height="22" rx="6" fill="#D97706"/>
    <text x="205" y="95" fill="#FFFFFF" font-size="9.4" font-weight="700" text-anchor="middle">账本一：社保税基平移专户（刚性优先，严禁计入新红利池）</text>
    <text x="26" y="118" fill="#78350F" font-size="8.6" font-weight="700">• 财源：广基非人力增加值平衡税（AVAC-Base）优先划入</text>
    <text x="26" y="135" fill="#451A03" font-size="8.3">• 用途：100% 兜底雇主社保费率阶梯下调（16.5% → 4.5%）及工资份额缺口</text>
    <text x="26" y="151" fill="#451A03" font-size="8.3">• 规模（S1 基准）：L1 1.80 万亿 → L2 5.20 万亿 → L3 9.50 万亿</text>
    <text x="26" y="167" fill="#92400E" font-size="8.1">• 作用：彻底根治“雇人交社保受罚、买 GPU 抵税获益”的逆向税楔歧视</text>

    <rect x="412" y="80" width="394" height="94" rx="7" fill="#EFF6FF" stroke="#1D5B8C" stroke-width="1.5"/>
    <rect x="412" y="80" width="394" height="22" rx="6" fill="#1D5B8C"/>
    <text x="609" y="95" fill="#FFFFFF" font-size="9.4" font-weight="700" text-anchor="middle">账本二：净新增文明红利池 F<tspan baseline-shift="sub" font-size="72%">t</tspan>（扣除账本一后的净增量）</text>
    <text x="424" y="118" fill="#0F2744" font-size="8.4">① ACE 超额租金附加税 + 目的地 AI 服务税净额（1.6 → 7.0 → 19.5 万亿）</text>
    <text x="424" y="134" fill="#0F2744" font-size="8.4">② NCEF 务实股本基金（超额利润风口权证 + 增量国资资源：0.8 → 2.0 → 6.0 万亿）</text>
    <text x="424" y="150" fill="#0F2744" font-size="8.4">③ 梯度土地房产税 LVT + 算电并网稀缺租（0.6 → 2.4 → 5.5 万亿）</text>
    <text x="424" y="166" fill="#0F2744" font-size="8.4">④ 算力外部性规制费 + 集体语料版权 + 政务净节流（0.4 → 1.2 → 2.5 万亿）</text>

    <line x1="609" y1="174" x2="609" y2="194" stroke="#475569" stroke-width="1.6" marker-end="url(#arr)"/>

    <!-- Layer 2: Smoothing Buffer -->
    <rect x="14" y="196" width="792" height="38" rx="6" fill="#F0FDFA" stroke="#0E7C7B" stroke-width="1.5"/>
    <text x="410" y="212" fill="#115E59" font-size="9.4" font-weight="700" text-anchor="middle">主权平准与宏观稳压层：AR(1) 指数平滑（ρ=0.70，分红标准差压降 58%）+ 1.5 年国债缓冲池</text>
    <text x="410" y="227" fill="#134E4A" font-size="8.2" text-anchor="middle">核心 CPI &lt; 0.5% 自动多释放缓冲池入 UBS/工资保险抗通缩；CPI &gt; 3.5% 自动留存边际超收，绝不冻结或限时作废公民法币</text>

    <line x1="112" y1="234" x2="112" y2="252" stroke="#0E7C7B" stroke-width="1.4" marker-end="url(#arrTeal)"/>
    <line x1="311" y1="234" x2="311" y2="252" stroke="#0E7C7B" stroke-width="1.4" marker-end="url(#arrTeal)"/>
    <line x1="510" y1="234" x2="510" y2="252" stroke="#0E7C7B" stroke-width="1.4" marker-end="url(#arrTeal)"/>
    <line x1="708" y1="234" x2="708" y2="252" stroke="#0E7C7B" stroke-width="1.4" marker-end="url(#arrTeal)"/>

    <!-- Layer 3: Four Tracks -->
    <rect x="14" y="254" width="190" height="70" rx="6" fill="#F8FAFC" stroke="#475569" stroke-width="1.2"/>
    <text x="109" y="270" fill="#0F2744" font-size="8.7" font-weight="700" text-anchor="middle">轨道 0：转型速度缓冲</text>
    <text x="109" y="284" fill="#0E7C7B" font-size="7.9" font-weight="700" text-anchor="middle">L1 20% → L2 12% → L3 5%</text>
    <text x="22" y="299" fill="#334155" font-size="7.7">• 强制工资保险（补差50%×24月）</text>
    <text x="22" y="312" fill="#334155" font-size="7.7">• 短时工作 + 生产力指数化工时</text>

    <rect x="214" y="254" width="192" height="70" rx="6" fill="#F8FAFC" stroke="#0E7C7B" stroke-width="1.4"/>
    <text x="310" y="270" fill="#0F766E" font-size="8.7" font-weight="700" text-anchor="middle">轨道 1：全民基础服务 UBS</text>
    <text x="310" y="284" fill="#0E7C7B" font-size="7.9" font-weight="700" text-anchor="middle">占比 35%–38%（锁死刚性品）</text>
    <text x="222" y="299" fill="#334155" font-size="7.7">• 公租安居 + 基本医保零自付</text>
    <text x="222" y="312" fill="#334155" font-size="7.7">• 免费 AI 导师 + 基础水电算力</text>

    <rect x="416" y="254" width="190" height="70" rx="6" fill="#EFF6FF" stroke="#1D5B8C" stroke-width="1.4"/>
    <text x="511" y="270" fill="#143A66" font-size="8.7" font-weight="700" text-anchor="middle">轨道 2：无条件文明分红 UBD</text>
    <text x="511" y="284" fill="#1D5B8C" font-size="7.9" font-weight="700" text-anchor="middle">L1 35% → L2 40% → L3 50%</text>
    <text x="424" y="299" fill="#334155" font-size="7.7">• 无限制法定人民币按月直发</text>
    <text x="424" y="312" fill="#334155" font-size="7.7">• 无福利悬崖 + 过渡 30% 软退坡 NIT</text>

    <rect x="616" y="254" width="190" height="70" rx="6" fill="#F8FAFC" stroke="#6366F1" stroke-width="1.2"/>
    <text x="711" y="270" fill="#3730A3" font-size="8.7" font-weight="700" text-anchor="middle">轨道 3：尊严与负熵生态 HDP</text>
    <text x="711" y="284" fill="#4F46E5" font-size="7.9" font-weight="700" text-anchor="middle">稳控 10%（防刷单/反共谋）</text>
    <text x="624" y="299" fill="#334155" font-size="7.7">• 机构化长护险与认证公益岗</text>
    <text x="624" y="312" fill="#334155" font-size="7.7">• 第三空间 + PoHO/RAG + 配对 QF</text>

    <!-- Bottom Guardrails -->
    <rect x="14" y="336" width="468" height="35" rx="5" fill="#FEF2F2" stroke="#B91C1C" stroke-width="1.2"/>
    <text x="248" y="351" fill="#991B1B" font-size="8.4" font-weight="700" text-anchor="middle">独立安全防线（反寄生与拔插头权）：关键基建 70%/30 天无 AI 回退审计</text>
    <text x="248" y="364" fill="#7F1D1D" font-size="7.7" text-anchor="middle">超 10²⁵ FLOPs 算力物理登记 + 皮古风险规制费 + AI 伴侣与信息流防成瘾强监管</text>

    <rect x="494" y="336" width="312" height="35" rx="5" fill="#F1F5F9" stroke="#475569" stroke-width="1.2"/>
    <text x="650" y="351" fill="#0F2744" font-size="8.4" font-weight="700" text-anchor="middle">独立国际支柱（务实全球公共品）</text>
    <text x="650" y="364" fill="#334155" font-size="7.7" text-anchor="middle">开源医疗/农教公共大模型 + 绿电推理公地 + 目的地征税权协调</text>
  </svg>
  <div class="fig-caption">注：全架构严格区分“存量社保税基平移（账本一）”与“净新增红利分配（账本二）”，从制度底层消除重复记账。</div>
</div>

<h1 style="margin-top:12px;"><span class="sec-num">第三章</span>五大核心科学机制与数理推演</h1>

<h2>3.1 机制一：高频复合触发器（SDCI）与 4 年贝叶斯证伪</h2>
<p>针对中国官方资金流量表劳动份额滞后 1.5—2 年的工程死穴，以及“如果冯骥错了（新工种与鲍莫尔照护业照常吸纳就业）怎么办”的认识论风险，HACS 设计了高频监测与自适应触发闭环：</p>
<ul>
  <li><strong>高频代理劳动份额</strong>：打通金税四期全电发票与个人所得税全员全额申报数据，按月计算代理指标 <math><msub><mover><mi>s</mi><mo>^</mo></mover><mi>L</mi></msub><mo>=</mo><mfrac><mrow><mo>∑</mo><msub><mi>W</mi><mtext>个税薪金</mtext></msub></mrow><mrow><mo>∑</mo><msub><mi>VA</mi><mtext>全电发票</mtext></msub></mrow></mfrac></math>（滞后 &lt; 30 天，年度与国家统计局正式核算校核），辅以 25–54 岁核心人群长期失业率、社保再就业流率 <math><msub><mi>r</mi><mi>t</mi></msub></math> 及“10 年前不存在的新职业占比”<math><msub><mi>n</mi><mi>t</mi></msub></math>。</li>
  <li><strong>去噪 CUSUM 变点检测与自动档位</strong>：对季度资本份额偏离量 <math><msub><mi>x</mi><mi>t</mi></msub><mo>=</mo><msub><mover><mi>s</mi><mo>^</mo></mover><mi>K</mi></msub><mo>(</mo><mi>t</mi><mo>)</mo><mo>−</mo><msub><mover><mi>s</mi><mo>^</mo></mover><mi>K</mi></msub><mo>(</mo><mtext>base</mtext><mo>)</mo></math> 运行单侧累积和控制图：</li>
</ul>

<div class="eq-box">
  <math display="block">
    <msub><mi>S</mi><mi>t</mi></msub><mo>=</mo><mo>max</mo><mrow><mo>(</mo><mn>0</mn><mo>,</mo><mspace width="0.25em"/><msub><mi>S</mi><mrow><mi>t</mi><mo>−</mo><mn>1</mn></mrow></msub><mo>+</mo><msub><mi>x</mi><mi>t</mi></msub><mo>−</mo><mi>k</mi><mo>)</mo></mrow>
    <mspace width="1.2em"/><mtext>当</mtext><mspace width="0.3em"/><msub><mi>S</mi><mi>t</mi></msub><mo>&gt;</mo><mi>h</mi><mspace width="0.3em"/><mtext>触发换档；</mtext>
    <mspace width="1.0em"/><mi>P</mi><mrow><mo>(</mo><mtext>严重冲击</mtext><mo>)</mo></mrow><mo>&gt;</mo><mfrac><mn>0.003</mn><mn>0.080</mn></mfrac><mo>≈</mo><mn>3.8</mn><mo>%</mo>
  </math>
  <div class="eq-note">取 k = 0.4 pp、h = 3.2 pp 时，平均误报周期约 59 年，对 1 pp/年真实资本份额抬升仅需 ~6 个季度即精准触发；决策论证明只要严重冲击概率 &gt; 3.8%，当下投入 0.2%–0.3% GDP 建轨即严格占优。</div>
</div>

<ul>
  <li><strong>4 年贝叶斯假说检验</strong>：设 <math><msub><mi>H</mi><mi>F</mi></msub></math>（冯骥成立：新职业占比年增 0 pp）与 <math><msub><mi>H</mi><mi>H</mi></msub></math>（历史重演：年增 0.5 pp），在年噪声 0.4 pp 与中性先验下，追踪 4 年即可达到 <strong>95% 后验置信度</strong>（0.95 或 0.04），在“十五五”内用实证终结争论。</li>
</ul>

<!-- ==================== PAGE 4: MECHANISMS 3.2 - 3.5 ==================== -->
<div class="page-break"></div>

<h2>3.2 机制二：双账本非扭曲财源 + ACE 税制 + 利润触发式认股权证</h2>
<ol>
  <li><strong>用 ACE（公司股权免税额法）取代纯 Brown 现金流税</strong>：借鉴 Mirrlees Review（2011）并在比利时、意大利经实证检验的最优公司税制，允许企业税前扣除正常股本回报（<math><msub><mi>r</mi><mtext>norm</mtext></msub><mo>⋅</mo><mi>E</mi></math>，约 8%）与 100% 研发费用，固定资产按经济寿命折旧，仅对<strong>高于正常资本回报的纯经济租金</strong>（集中于大模型权重、超级分发入口、垄断算力与能源瓶颈）课征 15%–35% 累进附加税（ACE-Rent）。既保持边际投资零扭曲，又彻底消除 Brown 税在 2027–2035 高 CapEx 建设期的<strong>负税收陷阱</strong>。</li>
  <li><strong>开放经济反外逃（修复 <i>R</i><sub>global</sub> 漏洞）</strong>：坚持<strong>目的地征税原则（Destination-Based）</strong>——凡向中国境内用户提供 AI 与自动化服务的主体，无论注册在境内或新加坡/开曼，一律按<strong>中国境内营收占比</strong>在支付清算与全电发票网关缴纳同等 ACE 超额租金附加税与数字服务税。同时<strong>严禁对民企全球股权实施年度无条件摊薄</strong>，消除初创团队“Day 1 出海注册”的制度诱因。</li>
  <li><strong>务实版国家文明股本基金（NCEF）双轨入池</strong>：
    <ul>
      <li><em>轨道 A（公共资源/财政补贴转优先股）</em>：参照 2025 年美国政府将芯片与国防补贴转为 Intel 9.9% 股权先例，凡获取国家西部低价绿电优先指标、国家级高质量公共语料授权或重大算力财政补贴的头部企业，按公允估值置换 <strong>5%–10% 无表决权优先股</strong>。</li>
      <li><em>轨道 B（超额暴利风口认股权证）</em>：仅当企业在华业务同时满足<strong>营业利润率 &gt; 25% 且年超额利润 &gt; 5 亿元</strong>时，将超额利润的 <strong>15%–20%</strong> 以无表决权分红优先股注入 NCEF（累计持股上限 20%）。初创企业、研发期亏损企业与薄利制造业 <strong>0 摊薄</strong>。</li>
    </ul>
  </li>
</ol>

<h2>3.3 机制三：四轨反通胀交付、工时指数化与主权平准平滑</h2>
<div class="two-col">
  <div class="mini-card">
    <h4>① 轨道 0：吸收“淘汰时钟加速”</h4>
    <p>稳态结构性失业满足 <math><msup><mi>U</mi><mo>*</mo></msup><mo>=</mo><mfrac><mi>δ</mi><mrow><mi>δ</mi><mo>+</mo><mi>r</mi></mrow></mfrac></math>。高替代（δ=6%）伴随低再吸收（r=15%）时，<math><msup><mi>U</mi><mo>*</mo></msup></math> 飙升至 <strong>28.6%</strong>。通过<strong>强制社会化工资保险</strong>（仅在重新上岗后补足 50% 薪资降幅×24 个月，反转道德风险）+ <strong>裁员前短时工作制</strong>，将 r 推升至 35%（压降 <math><msup><mi>U</mi><mo>*</mo></msup></math> 至 <strong>14.6%</strong>），并定向对接鲍莫尔成本病吸纳的医疗、照护与托育岗位。法定周工时依生产力自动缩减：</p>
    <div style="text-align:center;padding:3px 0;">
      <math><msub><mi>h</mi><mi>t</mi></msub><mo>=</mo><msub><mi>h</mi><mn>0</mn></msub><msup><mi>e</mi><mrow><mo>−</mo><mo>(</mo><msub><mi>g</mi><mi>A</mi></msub><mo>−</mo><msub><mi>g</mi><mi>Y</mi></msub><mo>)</mo><mi>t</mi></mrow></msup></math>
    </div>
    <p class="small-muted" style="margin:0;">当生产率增速超需求增速 3pp（5% vs 2%），40h→32h 四天工作制仅需 <strong>7.4 年</strong>即成为保就业刚需。</p>
  </div>
  <div class="mini-card">
    <h4>② 轨道 1 + 轨道 2：反房东收割与主权平滑</h4>
    <p>刚性住房供给弹性 <math><msub><mi>ε</mi><mi>s</mi></msub><mo>=</mo><mn>0.2</mn></math> 时，纯发钱有 <strong>23% 会被房东涨租吞噬</strong>；当 UBS 保障房扩容与梯度 LVT（首套自住全免）将有效弹性升至 3.0，房东截留骤降至 <strong>6%</strong>。UBD 坚持以<strong>无限制、不过期法定人民币</strong>直发（废除违背货币可替代性的限期数币），配合 <strong>AR(1) 指数平滑滤波器</strong>（ρ=0.70）+ 1.5 年国债缓冲池：</p>
    <div style="text-align:center;padding:3px 0;">
      <math><mfrac><mrow><mtext>Var</mtext><mo>(</mo><msub><mi>D</mi><mi>t</mi></msub><mo>)</mo></mrow><mrow><mtext>Var</mtext><mo>(</mo><msub><mi>Z</mi><mi>t</mi></msub><mo>)</mo></mrow></mfrac><mo>=</mo><mfrac><mrow><mn>1</mn><mo>−</mo><mi>ρ</mi></mrow><mrow><mn>1</mn><mo>+</mo><mi>ρ</mi></mrow></mfrac><mo>=</mo><mfrac><mn>0.30</mn><mn>1.70</mn></mfrac><mo>=</mo><mn>17.65</mn><mo>%</mo></math>
    </div>
    <p class="small-muted" style="margin:0;">方差压缩 <strong>82.3%</strong>、标准差压降 <strong>58.0%</strong>；L1–L2 低保改为 <strong>30% 软退坡负所得税（NIT）</strong>，彻底消灭 100% 福利悬崖。</p>
  </div>
</div>

<h2>3.4 机制四：防作弊的人类尊严、照护与文娱负熵生态（轨道 3 HDP）</h2>
<ul>
  <li><strong>破解“i型分化”与模型坍塌</strong>：① 推行硬件可信根级<strong>人类创作溯源认证（PoHO / C2PA）</strong>，将“纯人类生命时间投入”确立为稀缺溢价层；② 用<strong>“两层实用语料版税”</strong>替代不可计算的预训练 TRAK/Shapley——第一层由非营利集体版权组织按大模型商业营收统一收取预训练许可费，依语料收录份额与引用/同行评审指数分配；第二层在商业 Agent 实时 RAG 检索带 PoHO 签名内容时由网关按次触发微额分账；③ 立法要求日活超 5,000 万的分发平台划出 <strong>20%–25% 可审计探索流量池</strong>给独立中小人类创作者。</li>
  <li><strong>防刷单的尊严第二价值市场（严格稳控在 <i>F</i><sub><i>t</i></sub> 的 10%）</strong>：① <strong>机构化照护与公民服务（占 HDP 60%）</strong>：依托全国统筹长护险、认证社区托老托育中心与公益岗，对接 3.23 亿→4 亿+ 60 岁老龄人口真实陪伴照护刚需，通过被照护者生物特征核验与第三方随机抽检，根绝“家庭互刷工时”；② <strong>闲置写字楼改造免费“第三空间”（占 20%）</strong>：提供常设社区工坊、体育馆、剧场与图书馆运营经费，全面承接 Jahoda 五大就业潜功能；③ <strong>配对阻尼反共谋二次方资助（Pairwise-Bounded QF，占 20%）</strong>：引入投票人群重合度指数惩罚因子与随机公民陪审团复核，资助基层文艺与业余科研同时阻断刷票集团套利。</li>
</ul>

<h2>3.5 机制五：反寄生安全防线与务实全球公共品</h2>
<ul>
  <li><strong>物理保住“拔插头权”（破解冯骥 C4 寄生假说）</strong>：在重复博弈中，唯有检测概率 <math><mi>p</mi></math> 足够高、退出依赖成为可能，人类才敢踩刹车。HACS 强制规定：电网调度、金融清算、急诊医疗、航空铁路与粮食物流必须每年通过一次离线演练，证明脱离前沿大模型后仍能维持 <strong>≥70% 核心服务能力不少于 30 天</strong>；同步实施超 <math><msup><mn>10</mn><mn>25</mn></msup></math> FLOPs 算力物理登记、风险分级皮古规制费（定位为安全刹车而非主财源）及 AI 伴侣/算法信息流防成瘾强制设计标准。</li>
  <li><strong>务实全球支柱</strong>：放弃不切实际的 $1.1 万亿/年跨国现金转移，转向两项可单边/多边立即落地的全球公共品——向全球南方免费开放<strong>开源医疗/农业/基础教育公共大模型 + 西部绿电低价推理公地</strong>；并在联合国与 OECD 框架下推动确立<strong>AI 服务消费地目的地征税权</strong>。</li>
</ul>

<!-- ==================== PAGE 5: CHAPTER 4 QUANTITATIVE TABLES 1 & 2 ==================== -->
<div class="page-break"></div>

<h1><span class="sec-num">第四章</span>全口径定量精算与宏观均衡验证（2025 不变价）</h1>
<p>摒弃单一确定性预测和虚高增长假设，本章在充分计入中国人口负增长拖累（2025 年 14.05 亿→2045 年 12.65 亿，成人当量份额 12.83 亿→11.98 亿）的前提下，构建三类状态情景并逐项闭合双账本财源、宏观消费率与基尼系数。</p>

<h3>表 1：三类状态情景宏观基准（充分计入老龄化拖累，剔除 420 万亿虚高假设）</h3>
<table>
  <thead>
    <tr>
      <th style="width:17%;">状态情景</th>
      <th style="width:23%;">技术替代假设</th>
      <th class="c" style="width:13%;">2030 节点</th>
      <th class="c" style="width:13%;">2035 节点</th>
      <th class="c" style="width:13%;">2045 节点</th>
      <th style="width:21%;">HACS 自适应响应</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>S0：渐进/鲍莫尔主导</strong><br><span class="small-muted">冯骥预言部分落空</span></td>
      <td><i>σ</i><sub>cog</sub> ≈ 1.0–1.2，新工种与人类服务吸纳就业</td>
      <td class="c">172 万亿 (4.2%)<br>Δ<i>s</i><sub><i>K</i></sub> ≈ +2pp</td>
      <td class="c">205 万亿 (3.5%)<br>Δ<i>s</i><sub><i>K</i></sub> ≈ +4pp</td>
      <td class="c">262 万亿 (2.5%)<br>Δ<i>s</i><sub><i>K</i></sub> ≈ +5pp</td>
      <td>停留 L0/L1 轻载休眠，净红利支出 <strong>&lt; 1.0% GDP</strong>，零制度浪费</td>
    </tr>
    <tr class="highlight-row">
      <td><strong>S1：基准深度替代</strong><br><span class="small-muted">本方案主测算基准</span></td>
      <td><i>σ</i><sub>cog</sub> ≈ 1.8–2.5，35%–65% 认知与常规任务被替代</td>
      <td class="c">176 万亿 (4.6%)<br>Δ<i>s</i><sub><i>K</i></sub> = +5pp</td>
      <td class="c">222 万亿 (4.8%)<br>Δ<i>s</i><sub><i>K</i></sub> = +14pp</td>
      <td class="c">322 万亿 (3.8%)<br>Δ<i>s</i><sub><i>K</i></sub> = +24pp</td>
      <td>平稳依次触发 <strong>L1→L2→L3</strong>，净红利池达 <strong>33.50 万亿（10.4% GDP）</strong></td>
    </tr>
    <tr>
      <td><strong>S2：强 AGI 奇点</strong><br><span class="small-muted">冯骥极端预言兑现</span></td>
      <td><i>σ</i><sub>cog</sub> &gt; 3.0，&gt;80% 任务自动化，AI 全要素生产率跃升</td>
      <td class="c">181 万亿 (5.2%)<br>Δ<i>s</i><sub><i>K</i></sub> = +8pp</td>
      <td class="c">248 万亿 (6.5%)<br>Δ<i>s</i><sub><i>K</i></sub> = +22pp</td>
      <td class="c">403 万亿 (5.0%)<br>Δ<i>s</i><sub><i>K</i></sub> = +34pp</td>
      <td>自动加速扩容至 <strong>L3+</strong>，2045 净红利池跃升至 <strong>~58.0 万亿（14.4% GDP）</strong></td>
    </tr>
  </tbody>
</table>

<h3>表 2：S1 基准情景双账本财源严密闭合表（万亿元，2025 不变价）</h3>
<table>
  <thead>
    <tr>
      <th style="width:32%;">财政账本与收入科目</th>
      <th class="r" style="width:13%;">L1 (~2030)<br>Y=176 / +5pp</th>
      <th class="r" style="width:13%;">L2 (~2035)<br>Y=222 / +14pp</th>
      <th class="r" style="width:13%;">L3 (~2045)<br>Y=322 / +24pp</th>
      <th style="width:29%;">存量-流量与最优税率校验</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sub-row">
      <td><strong>【账本一】社保税基平移专户（不计入 <i>F</i><sub><i>t</i></sub>）</strong></td>
      <td class="r"><strong>1.80</strong> (1.02%)</td>
      <td class="r"><strong>5.20</strong> (2.34%)</td>
      <td class="r"><strong>9.50</strong> (2.95%)</td>
      <td>100% 优先补足雇主社保降费（16.5%→4.5%）及劳动份额萎缩缺口</td>
    </tr>
    <tr>
      <td>① NCEF 基金提取 + 增量国资/公地资源分红</td>
      <td class="r">0.80</td>
      <td class="r">2.00</td>
      <td class="r">6.00</td>
      <td>NCEF 净值 <strong>12→33→110 万亿</strong>（实收 5.5%/提 3.5–4.0%，年注 1.8–2.4% GDP 权证）</td>
    </tr>
    <tr>
      <td>② ACE 超额租金税 + AVAC 净额 + 目的地 AI 税</td>
      <td class="r">1.60</td>
      <td class="r">7.00</td>
      <td class="r">19.50</td>
      <td>毛税收 3.4→12.2→29.0 万亿，<strong>全额扣除账本一后的真实净剩余</strong></td>
    </tr>
    <tr>
      <td>③ 梯度土地房产价值税（LVT）+ 算电并网租</td>
      <td class="r">0.60</td>
      <td class="r">2.40</td>
      <td class="r">5.50</td>
      <td>占 GDP 0.34%→1.08%→1.71%（对标 OECD 财产税 1.8% 均值），兼治房东收割</td>
    </tr>
    <tr>
      <td>④ 算力规制费 + 语料集体版权 + AI 政务净节流</td>
      <td class="r">0.40</td>
      <td class="r">1.20</td>
      <td class="r">2.50</td>
      <td>严禁将存量低保重复算为新增节流</td>
    </tr>
    <tr class="highlight-row">
      <td>【账本二】净新增文明红利池 <i>F</i><sub><i>t</i></sub> 合计</td>
      <td class="r">3.40 (1.93%)</td>
      <td class="r">12.60 (5.68%)</td>
      <td class="r">33.50 (10.40%)</td>
      <td>零国债透支、零基础货币超发</td>
    </tr>
    <tr class="total-row">
      <td>全口径资本端现金流再分配（账本一+二）</td>
      <td class="r">5.20 (2.95%)</td>
      <td class="r">17.80 (8.02%)</td>
      <td class="r">43.00 (13.35%)</td>
      <td>占 Δ<i>s</i><sub><i>K</i></sub>·<i>Y</i> 的 <strong>59.1% / 57.3% / 55.6%</strong>；含非现金权证总提取 <strong>62%–68%</strong>（严守 Saez 50–73% 带与 80% 拉弗上限）</td>
    </tr>
  </tbody>
</table>

<div class="callout teal">
  <div class="callout-title">财政审慎性说明：为何这组数字经得起财政预算与宏观双重拷问？</div>
  <p style="margin-bottom:0;">方案 B 承诺 2045 年单人无条件包 3,245 元/月（折合购买力 5,500 元），建立在 <strong>420 万亿虚高 GDP + 360 万亿不自洽国资基金 + 未扣 9 万亿社保缺口</strong> 之上；而 HACS 在 <strong>322 万亿审慎 GDP、全额先扣社保平移专户、拒绝掠夺性年股权摊薄</strong> 的硬约束下，依然严格证明仅靠纯经济租金与风口权证，就能在 L3 为三口之家提供 <strong>5,232 元/月（真实购买力约 6,300–6,800 元/月）</strong> 的无条件体面兜底；一旦强 AGI 爆发（S2），自动触发机制将其无缝放大至 <strong>9,054 元/月</strong>。</p>
</div>

<!-- ==================== PAGE 6: CHARTS & TABLE 3 ==================== -->
<div class="page-break"></div>

<div class="fig-box">
  <div class="fig-title">图 2：HACS 资金池双账本结构（左）与宏观需求闭合/基尼压降均衡验证（右）</div>
  <svg viewBox="0 0 820 232" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:'Microsoft YaHei',sans-serif;">
    <text x="195" y="16" fill="#0F2744" font-size="9.5" font-weight="700" text-anchor="middle">双账本资本端再分配规模对比（万亿元，2025不变价）</text>
    <line x1="48" y1="185" x2="380" y2="185" stroke="#94A3B8" stroke-width="1"/>
    <line x1="48" y1="146" x2="380" y2="146" stroke="#E2E8F0" stroke-width="0.8" stroke-dasharray="3,2"/>
    <line x1="48" y1="107" x2="380" y2="107" stroke="#E2E8F0" stroke-width="0.8" stroke-dasharray="3,2"/>
    <line x1="48" y1="68"  x2="380" y2="68"  stroke="#E2E8F0" stroke-width="0.8" stroke-dasharray="3,2"/>
    <line x1="48" y1="29"  x2="380" y2="29"  stroke="#E2E8F0" stroke-width="0.8" stroke-dasharray="3,2"/>
    <text x="42" y="188" fill="#64748B" font-size="8" text-anchor="end">0</text>
    <text x="42" y="149" fill="#64748B" font-size="8" text-anchor="end">20</text>
    <text x="42" y="110" fill="#64748B" font-size="8" text-anchor="end">40</text>
    <text x="42" y="71"  fill="#64748B" font-size="8" text-anchor="end">60</text>
    <text x="42" y="32"  fill="#64748B" font-size="8" text-anchor="end">80</text>

    <rect x="72" y="178.4" width="46" height="6.6" fill="#1D5B8C"/>
    <rect x="72" y="174.9" width="46" height="3.5" fill="#F59E0B"/>
    <text x="95" y="171" fill="#0F2744" font-size="7.8" font-weight="700" text-anchor="middle">5.2</text>
    <text x="95" y="198" fill="#334155" font-size="8" font-weight="700" text-anchor="middle">L1 (S1)</text>
    <text x="95" y="208" fill="#64748B" font-size="7.2" text-anchor="middle">净池 3.4</text>

    <rect x="150" y="160.4" width="46" height="24.6" fill="#1D5B8C"/>
    <rect x="150" y="150.3" width="46" height="10.1" fill="#F59E0B"/>
    <text x="173" y="146" fill="#0F2744" font-size="7.8" font-weight="700" text-anchor="middle">17.8</text>
    <text x="173" y="198" fill="#334155" font-size="8" font-weight="700" text-anchor="middle">L2 (S1)</text>
    <text x="173" y="208" fill="#64748B" font-size="7.2" text-anchor="middle">净池 12.6</text>

    <rect x="228" y="119.7" width="46" height="65.3" fill="#1D5B8C"/>
    <rect x="228" y="101.2" width="46" height="18.5" fill="#F59E0B"/>
    <text x="251" y="97" fill="#0F2744" font-size="7.8" font-weight="700" text-anchor="middle">43.0</text>
    <text x="251" y="198" fill="#334155" font-size="8" font-weight="700" text-anchor="middle">L3 (S1)</text>
    <text x="251" y="208" fill="#64748B" font-size="7.2" text-anchor="middle">净池 33.5</text>

    <rect x="306" y="71.9" width="46" height="113.1" fill="#0E7C7B"/>
    <rect x="306" y="38.0" width="46" height="33.9" fill="#F59E0B"/>
    <text x="329" y="34" fill="#0F766E" font-size="7.8" font-weight="700" text-anchor="middle">75.4</text>
    <text x="329" y="198" fill="#0F766E" font-size="8" font-weight="700" text-anchor="middle">L3+ (S2)</text>
    <text x="329" y="208" fill="#0F766E" font-size="7.2" text-anchor="middle">净池 58.0</text>

    <rect x="52" y="216" width="10" height="8" fill="#1D5B8C"/>
    <text x="66" y="223" fill="#334155" font-size="7.5">账本二：净红利池 F<tspan baseline-shift="sub" font-size="70%">t</tspan>（S1）</text>
    <rect x="180" y="216" width="10" height="8" fill="#0E7C7B"/>
    <text x="194" y="223" fill="#334155" font-size="7.5">强AGI净池（S2）</text>
    <rect x="275" y="216" width="10" height="8" fill="#F59E0B"/>
    <text x="289" y="223" fill="#334155" font-size="7.5">账本一：社保平移专户</text>

    <line x1="406" y1="12" x2="406" y2="222" stroke="#CBD5E1" stroke-width="1" stroke-dasharray="4,3"/>

    <text x="612" y="16" fill="#0F2744" font-size="9.5" font-weight="700" text-anchor="middle">无干预 vs HACS：核心均衡指标对照</text>
    <line x1="452" y1="185" x2="796" y2="185" stroke="#94A3B8" stroke-width="1"/>
    <line x1="452" y1="141" x2="796" y2="141" stroke="#E2E8F0" stroke-width="0.8" stroke-dasharray="3,2"/>
    <line x1="452" y1="97"  x2="796" y2="97"  stroke="#E2E8F0" stroke-width="0.8" stroke-dasharray="3,2"/>
    <line x1="452" y1="53"  x2="796" y2="53"  stroke="#E2E8F0" stroke-width="0.8" stroke-dasharray="3,2"/>
    <text x="446" y="188" fill="#64748B" font-size="7.8" text-anchor="end">0.0</text>
    <text x="446" y="144" fill="#64748B" font-size="7.8" text-anchor="end">0.20</text>
    <text x="446" y="100" fill="#64748B" font-size="7.8" text-anchor="end">0.40</text>
    <text x="446" y="56"  fill="#64748B" font-size="7.8" text-anchor="end">0.60</text>

    <rect x="472" y="113.9" width="28" height="71.1" fill="#EF4444" opacity="0.82"/>
    <text x="486" y="110" fill="#991B1B" font-size="7.5" font-weight="700" text-anchor="middle">32.3%</text>
    <rect x="504" y="95.9" width="28" height="89.1" fill="#0E7C7B"/>
    <text x="518" y="92" fill="#0F766E" font-size="7.5" font-weight="700" text-anchor="middle">40.5%</text>
    <text x="502" y="198" fill="#334155" font-size="7.8" font-weight="700" text-anchor="middle">L2 广义消费率</text>
    <text x="502" y="208" fill="#64748B" font-size="7" text-anchor="middle">（抗需求休克）</text>

    <rect x="562" y="64.0" width="28" height="121.0" fill="#EF4444" opacity="0.82"/>
    <text x="576" y="60" fill="#991B1B" font-size="7.5" font-weight="700" text-anchor="middle">0.55</text>
    <rect x="594" y="79.4" width="28" height="105.6" fill="#1D5B8C"/>
    <text x="608" y="75" fill="#0F2744" font-size="7.5" font-weight="700" text-anchor="middle">0.48</text>
    <text x="592" y="198" fill="#334155" font-size="7.8" font-weight="700" text-anchor="middle">L2 DINA基尼</text>
    <text x="592" y="208" fill="#64748B" font-size="7" text-anchor="middle">（−0.069）</text>

    <rect x="652" y="44.2" width="28" height="140.8" fill="#EF4444" opacity="0.82"/>
    <text x="666" y="40" fill="#991B1B" font-size="7.5" font-weight="700" text-anchor="middle">0.64</text>
    <rect x="684" y="69.5" width="28" height="115.5" fill="#1D5B8C"/>
    <text x="698" y="65" fill="#0F2744" font-size="7.5" font-weight="700" text-anchor="middle">0.525</text>
    <text x="682" y="198" fill="#334155" font-size="7.8" font-weight="700" text-anchor="middle">L3 DINA基尼</text>
    <text x="682" y="208" fill="#64748B" font-size="7" text-anchor="middle">（−0.115）</text>

    <rect x="738" y="64.0" width="24" height="121.0" fill="#EF4444" opacity="0.82"/>
    <text x="750" y="60" fill="#991B1B" font-size="7.5" font-weight="700" text-anchor="middle">0.55</text>
    <rect x="765" y="97.0" width="24" height="88.0" fill="#0E7C7B"/>
    <text x="777" y="93" fill="#0F766E" font-size="7.5" font-weight="700" text-anchor="middle">0.40</text>
    <text x="764" y="198" fill="#334155" font-size="7.8" font-weight="700" text-anchor="middle">L3 扩展基尼</text>
    <text x="764" y="208" fill="#64748B" font-size="7" text-anchor="middle">（低于2025基线）</text>

    <rect x="515" y="216" width="10" height="8" fill="#EF4444" opacity="0.82"/>
    <text x="529" y="223" fill="#334155" font-size="7.5">无干预自然演化</text>
    <rect x="612" y="216" width="10" height="8" fill="#1D5B8C"/>
    <rect x="624" y="216" width="10" height="8" fill="#0E7C7B"/>
    <text x="638" y="223" fill="#334155" font-size="7.5">HACS 实施后均衡（严格口径）</text>
  </svg>
  <div class="fig-caption">注：右侧消费率已严格扣除资本家消费下降（−<i>c</i><sub><i>K</i></sub>·Δ<i>T</i>）；基尼系数严格采用 Kakwani-Lambert 分解并分离 DINA 与扩展居民口径。</div>
</div>

<h3>表 3：四轨分配明细、居民真实获得感与均衡闭环（2025 不变价）</h3>
<table>
  <thead>
    <tr>
      <th style="width:32%;">交付轨道与民生均衡指标</th>
      <th class="c" style="width:16%;">L1 (S1 ~2030)</th>
      <th class="c" style="width:17%;">L2 (S1 ~2035)</th>
      <th class="c" style="width:17%;">L3 (S1 ~2045)</th>
      <th class="c" style="width:18%;">L3+ 强 AGI (S2)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>轨道 0：转型缓冲（工资保险 + 短时工作）</strong></td>
      <td class="c">0.68 万亿 (20%)</td>
      <td class="c">1.51 万亿 (12%)</td>
      <td class="c">1.67 万亿 (5%)</td>
      <td class="c">~2.90 万亿 (5%)</td>
    </tr>
    <tr>
      <td><strong>轨道 1：全民基础服务包 UBS</strong></td>
      <td class="c">1.19 万亿 (35%)<br><span class="small-muted">72 元/人/月</span></td>
      <td class="c">4.79 万亿 (38%)<br><span class="small-muted">296 元/人/月</span></td>
      <td class="c">11.73 万亿 (35%)<br><span class="small-muted">773 元/人/月</span></td>
      <td class="c">~20.30 万亿 (35%)<br><span class="small-muted">1,337 元/人/月</span></td>
    </tr>
    <tr>
      <td><strong>轨道 2：无条件文明股分红 UBD（法币）</strong></td>
      <td class="c">1.19 万亿 (35%)<br><span class="small-muted">成人77 / 未成年39元</span></td>
      <td class="c">5.04 万亿 (40%)<br><span class="small-muted">成人332 / 未成年166元</span></td>
      <td class="c">16.75 万亿 (50%)<br><span class="small-muted">成人1,165 / 未成年583元</span></td>
      <td class="c">~29.00 万亿 (50%)<br><span class="small-muted">成人2,017 / 未成年1,009元</span></td>
    </tr>
    <tr class="highlight-row">
      <td>单身成人无条件总包（UBD + UBS）</td>
      <td class="c">149 元/月</td>
      <td class="c">628 元/月<br><span class="small-muted">+ 30%软退坡 NIT</span></td>
      <td class="c">1,938 元/月<br><span class="small-muted">2.47×2025加权低保</span></td>
      <td class="c">3,354 元/月</td>
    </tr>
    <tr class="sub-row">
      <td><strong>三口之家（2大1小）无条件总包</strong></td>
      <td class="c"><strong>409 元/月</strong></td>
      <td class="c"><strong>1,718 元/月</strong></td>
      <td class="c"><strong>5,232 元/月</strong><br><span class="small-muted">（6.28 万元/年）</span></td>
      <td class="c"><strong>9,054 元/月</strong><br><span class="small-muted">（10.86 万元/年）</span></td>
    </tr>
    <tr>
      <td>计入保守 AI 消费篮子降价 20%–30% 实际购买力</td>
      <td class="c">点亮确权账户</td>
      <td class="c">单人 ~720–780 元</td>
      <td class="c">单人 <strong>2,330–2,520 元</strong><br>三口 <strong>6,280–6,800 元</strong></td>
      <td class="c">单人 <strong>4,000–4,350 元</strong><br>三口 <strong>1.09–1.18 万元</strong></td>
    </tr>
    <tr>
      <td><strong>轨道 3：防作弊尊严与负熵生态 HDP</strong></td>
      <td class="c">0.34 万亿 (10%)<br><span class="small-muted">照护公益 ~400 万人</span></td>
      <td class="c">1.26 万亿 (10%)<br><span class="small-muted">照护公益 ~1,400 万人</span></td>
      <td class="c">3.35 万亿 (10%)<br><span class="small-muted">照护公益 3,500–4,000万</span></td>
      <td class="c">~5.80 万亿 (10%)<br><span class="small-muted">照护公益 ~6,000 万人</span></td>
    </tr>
    <tr>
      <td><strong>宏观需求闭合与基尼均衡结果</strong></td>
      <td class="c">阻断分化加速<br>需求温和可控</td>
      <td class="c">广义消费率 <strong>40.5%</strong><br>DINA 基尼 <strong>0.48</strong></td>
      <td class="c">广义消费率 <strong>&gt;42%</strong><br>扩展基尼 <strong>0.39–0.41</strong></td>
      <td class="c">广义消费率 <strong>&gt;45%</strong><br>扩展基尼 <strong>0.36–0.38</strong></td>
    </tr>
  </tbody>
</table>

<div class="callout">
  <div class="callout-title">宏观周期与结构双重对冲边界（修正马科维茨负相关假设）</div>
  <p style="margin-bottom:0;">当冲击来源于<strong>技术自动化加速（<i>θ</i> 上升）</strong>时，工资与红利严格负相关（Cov(<i>wL</i>, <i>D</i>) &lt; 0），HACS 发挥“宏观失业看跌期权”作用；但当遭遇<strong>总需求衰退或金融危机（<i>Y</i> 下行）</strong>时，工资与税收会同向萎缩（Cov &gt; 0）。因此本方案同步配置 <strong>1.5 年国债平准缓冲池 + AR(1) 滤波</strong>，在顺周期自动蓄水、逆周期超额放水，确保居民月度分红在极端股灾下波动仍锁死在 ±3.5% 以内。</p>
</div>

<!-- ==================== PAGE 7: CHAPTER 5 ROADMAP & CAUSAL DESIGN ==================== -->
<div class="page-break"></div>

<h1><span class="sec-num">第五章</span>触发式实施路线图（2027–2045）与双层因果验证</h1>

<div class="fig-box">
  <div class="fig-title">图 3：HACS 状态触发式四阶段实施路线图（按实证变点换档，不赌单一奇点时间表）</div>
  <svg viewBox="0 0 820 126" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:'Microsoft YaHei',sans-serif;">
    <defs>
      <marker id="arrRoad" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#143A66"/>
      </marker>
    </defs>
    <rect x="8" y="8" width="184" height="110" rx="6" fill="#F8FAFC" stroke="#475569" stroke-width="1.4"/>
    <rect x="8" y="8" width="184" height="24" rx="5" fill="#334155"/>
    <text x="100" y="24" fill="#FFFFFF" font-size="8.8" font-weight="700" text-anchor="middle">Phase 0：筹备与实证</text>
    <text x="100" y="45" fill="#0F2744" font-size="8" font-weight="700" text-anchor="middle">2027–2028 | 0.2%–0.3% GDP</text>
    <text x="16" y="61" fill="#334155" font-size="7.6">• 上线金税四期 SDCI 触发大盘</text>
    <text x="16" y="75" fill="#334155" font-size="7.6">• 立法通过触发公式（D=0 启动）</text>
    <text x="16" y="89" fill="#334155" font-size="7.6">• 双层因果试点（3.5万户+15县）</text>
    <text x="16" y="103" fill="#334155" font-size="7.6">• 颁布 70%/30天回退与 PoHO 国标</text>

    <line x1="192" y1="63" x2="212" y2="63" stroke="#143A66" stroke-width="1.8" marker-end="url(#arrRoad)"/>

    <rect x="216" y="8" width="184" height="110" rx="6" fill="#EFF6FF" stroke="#1D5B8C" stroke-width="1.4"/>
    <rect x="216" y="8" width="184" height="24" rx="5" fill="#1D5B8C"/>
    <text x="308" y="24" fill="#FFFFFF" font-size="8.8" font-weight="700" text-anchor="middle">Phase 1：L1 触发启航</text>
    <text x="308" y="45" fill="#143A66" font-size="7.9" font-weight="700" text-anchor="middle">触发：Δs<tspan baseline-shift="sub" font-size="70%">K</tspan> ≥ 3pp | F<tspan baseline-shift="sub" font-size="70%">t</tspan> ~1.9% GDP</text>
    <text x="224" y="61" fill="#1E293B" font-size="7.6">• 首轮雇主社保降费（−3pp）与对冲</text>
    <text x="224" y="75" fill="#1E293B" font-size="7.6">• 上线强制工资保险与短时工作制</text>
    <text x="224" y="89" fill="#1E293B" font-size="7.6">• 全民点亮文明股账户 + 补贴转股</text>
    <text x="224" y="103" fill="#1E293B" font-size="7.6">• RAG 实时版税网关 &amp; 4年贝叶斯校准</text>

    <line x1="400" y1="63" x2="420" y2="63" stroke="#143A66" stroke-width="1.8" marker-end="url(#arrRoad)"/>

    <rect x="424" y="8" width="184" height="110" rx="6" fill="#F0FDFA" stroke="#0E7C7B" stroke-width="1.4"/>
    <rect x="424" y="8" width="184" height="24" rx="5" fill="#0E7C7B"/>
    <text x="516" y="24" fill="#FFFFFF" font-size="8.8" font-weight="700" text-anchor="middle">Phase 2：L2 深度换轨</text>
    <text x="516" y="45" fill="#115E59" font-size="7.9" font-weight="700" text-anchor="middle">触发：Δs<tspan baseline-shift="sub" font-size="70%">K</tspan> ≥ 10pp | F<tspan baseline-shift="sub" font-size="70%">t</tspan> ~5.7% GDP</text>
    <text x="432" y="61" fill="#1E293B" font-size="7.6">• 全面启用 ACE 租金税与梯度 LVT</text>
    <text x="432" y="75" fill="#1E293B" font-size="7.6">• 法定周工时向 32–35h 自动过渡</text>
    <text x="432" y="89" fill="#1E293B" font-size="7.6">• 闲置商办转公租房与社区第三空间</text>
    <text x="432" y="103" fill="#1E293B" font-size="7.6">• 低保转 30% 软退坡 NIT；照护 1400 万</text>

    <line x1="608" y1="63" x2="628" y2="63" stroke="#143A66" stroke-width="1.8" marker-end="url(#arrRoad)"/>

    <rect x="632" y="8" width="180" height="110" rx="6" fill="#FEF3C7" stroke="#B45309" stroke-width="1.5"/>
    <rect x="632" y="8" width="180" height="24" rx="5" fill="#B45309"/>
    <text x="722" y="24" fill="#FFFFFF" font-size="8.8" font-weight="700" text-anchor="middle">Phase 3：L3 后劳作稳态</text>
    <text x="722" y="45" fill="#92400E" font-size="7.8" font-weight="700" text-anchor="middle">触发：Δs<tspan baseline-shift="sub" font-size="70%">K</tspan> ≥ 20pp | F<tspan baseline-shift="sub" font-size="70%">t</tspan> ~10.4% GDP</text>
    <text x="640" y="61" fill="#451A03" font-size="7.6">• NCEF 破 110 万亿形成永久基座</text>
    <text x="640" y="75" fill="#451A03" font-size="7.6">• 三口之家无条件体面兜底 5,232元/月</text>
    <text x="640" y="89" fill="#451A03" font-size="7.6">• 3,500–4,000 万认证照护与创意岗</text>
    <text x="640" y="103" fill="#451A03" font-size="7.6">• 人类回退红线常态化 + 开源公地输出</text>
  </svg>
</div>

<h2>5.1 Phase 0 双层严谨因果实证设计（修复街道级实验统计错误）</h2>
<p>为避免方案 B“在深圳/杭州单个街道跑 RCT 测本地房租与 CPI 溢出”导致的市场泄露（SUTVA 违背）与统计功效不足（市场级变量社区内 <i>ρ</i><sub>ICC</sub> → 1），HACS 在 2027–2028 年采用<strong>微宏观解耦的双层识别设计</strong>：</p>
<table>
  <thead>
    <tr>
      <th style="width:19%;">实验层级</th>
      <th style="width:27%;">抽样框架与地理边界</th>
      <th style="width:27%;">因果识别与计量方法</th>
      <th style="width:27%;">核心待校准参数</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>第一层：微观家庭与个体行为实验</strong></td>
      <td>覆盖 3–5 类不同 AI 暴露度城市群，随机抽取 <strong>120–150 个社区集群、约 3.5 万户</strong>高频追踪面板（含 8 项主指标多重检验校正）</td>
      <td>群组随机对照试验（Cluster-RCT）+ Benjamini-Hochberg FDR 假阳性控制 + 分位数处理效应（QTE）识别异质性受损者</td>
      <td>劳动供给收入弹性 <i>ε</i><sub>inc</sub>、工资保险对再吸收率 <i>r</i> 的提升幅度、PHQ-9 抑郁量表与 Jahoda 福祉指数变化</td>
    </tr>
    <tr>
      <td><strong>第二层：宏观本地一般均衡溢出实验</strong></td>
      <td>遴选 <strong>10–15 个经济与居住相对闭环的县 / 独立地级市</strong>（杜绝跨街道通勤与租房泄露），实施交错整县 UBS+UBD 试点</td>
      <td><strong>Callaway–Sant'Anna 交错双重差分（Staggered DiD）+ 合成控制法（SCM）+ Bartik AI 暴露度工具变量 + 门槛聚集效应（Bunching）检验</strong></td>
      <td>真实房租资本化截留率、本地核心 CPI 传导弹性、5 亿超额利润权证门槛处的企业拆壳避税弹性</td>
    </tr>
  </tbody>
</table>

<h2>5.2 季度治理仪表盘与可证伪退出红线</h2>
<p>为防止古德哈特定律（指标一旦成为考核目标就会被博弈扭曲）与主权基金政治俘获，由独立统计委员会按季向全社会公开八大核心指标，并设定明确的<strong>动态校准与熔断边界</strong>：</p>
<div class="two-col">
  <div class="mini-card">
    <h4>季度公开 KPI 仪表盘（8 项核心指标）</h4>
    <ol style="margin:0;padding-left:16px;font-size:8pt;">
      <li>金税四期高频代理劳动份额 <i>ŝ</i><sub><i>L</i></sub><sup>GT4</sup> 与官方核算校核差；</li>
      <li>AI 岗位替代流率 <i>δ</i> 与再吸收流率 <i>r</i>；</li>
      <li>10 年前不存在的新职业就业占比年增量（贝叶斯证伪项）；</li>
      <li>全国居民实际中位数工资与顶端 0.1% 资本收入份额；</li>
      <li>算力集群与超级分发平台赫芬达尔集中度指数（HHI）；</li>
      <li>五大关键基础设施年度“70%/30 天无 AI 回退”实测得分；</li>
      <li>腰部人类创作者收入份额与 PoHO/RAG 版税规模；</li>
      <li>非就业人群 Jahoda 五维福祉与心理健康指标。</li>
    </ol>
  </div>
  <div class="mini-card">
    <h4>受托治理防俘获与可证伪退出机制</h4>
    <ul style="margin:0;padding-left:16px;font-size:8pt;">
      <li><strong>NCEF 挪威式治理</strong>：立法确立“纯被动财务持股（无表决权）+ 固定 3.5%–4.0% 提取规则 + 全链条独立审计”，严防借基金干预民企经营或挪作地方债兜底。</li>
      <li><strong>避税熔断校准</strong>：若 Bunching 检验发现 5 亿超额利润门槛处出现显著企业拆分聚集，自动将阶梯跳变税率改为平滑连续超额累进曲线。</li>
      <li><strong>反向证伪降档</strong>：若连续 4 年贝叶斯后验支持 <i>H</i><sub><i>H</i></sub>（新任务持续涌现、Δ<i>s</i><sub><i>K</i></sub> &lt; 3pp），系统自动锁定在 L0/L1 轻载状态，将主要公共资源留给普惠医疗、教育与正常市场创新。</li>
    </ul>
  </div>
</div>

<div class="callout amber" style="margin-top:8px;">
  <div class="callout-title">结语：经得起科学拷问的“文明底线自由”</div>
  <p style="margin-bottom:0;">冯骥提出的终极追问，本质上是工业时代“劳动换生存、绩效换尊严”旧契约瓦解后的制度重建工程。HACS 不依赖乌托邦式的全球强制征税，也不靠虚构 420 万亿 GDP 与重复记账来粉饰高额承诺，而是通过<strong>双账本严格闭合、高频触发自适应、ACE 租金捕获、UBS+UBD 反通胀交付、防作弊人类照护与创作生态，以及物理可验证的人类回退红线</strong>证明：即便在最严谨的财政与经济学硬约束下，人类依然完全有能力把 AI 创造的丰裕转化为全体公民体面的底线自由——让“人成为生产的目的，而不是生产的手段”从哲学呼吁变为可计算、可审计、可落地的现代文明操作系统。</p>
</div>

</body>
</html>
"""

import tempfile

repo_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
out_pdf_wsl = os.path.join(repo_root, "HACS_post_ai_new_solution.pdf")

# Detect Chromium / Edge executable across Linux & WSL-Windows
edge_candidates = [
    "/mnt/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe",
    "/mnt/c/Program Files/Microsoft/Edge/Application/msedge.exe",
    "/mnt/c/Program Files/Google/Chrome/Application/chrome.exe",
    shutil.which("google-chrome"),
    shutil.which("chromium"),
    shutil.which("chromium-browser"),
]
edge_exe = next((p for p in edge_candidates if p and os.path.exists(p)), None)
if not edge_exe:
    raise RuntimeError("No Chromium/Edge browser found to render PDF.")

is_win_exe = edge_exe.endswith(".exe")
if is_win_exe:
    win_tmp_base = subprocess.check_output(["cmd.exe", "/c", "echo %TEMP%"], text=True).strip()
    win_tmp_dir = os.path.join(win_tmp_base, "hacs_pdf_build")
    win_tmp_wsl = subprocess.check_output(["wslpath", "-u", win_tmp_dir], text=True).strip()
    os.makedirs(win_tmp_wsl, exist_ok=True)
    win_html_wsl = os.path.join(win_tmp_wsl, "hacs_new_solution.html")
    win_pdf_wsl = os.path.join(win_tmp_wsl, "HACS_post_ai_new_solution.pdf")
    with open(win_html_wsl, "w", encoding="utf-8") as f:
        f.write(HTML_CONTENT)
    win_html_arg = "file:///" + os.path.join(win_tmp_dir, "hacs_new_solution.html").replace("\\", "/")
    win_pdf_arg = os.path.join(win_tmp_dir, "HACS_post_ai_new_solution.pdf")
else:
    win_tmp_wsl = tempfile.mkdtemp(prefix="hacs_pdf_build_")
    win_html_wsl = os.path.join(win_tmp_wsl, "hacs_new_solution.html")
    win_pdf_wsl = os.path.join(win_tmp_wsl, "HACS_post_ai_new_solution.pdf")
    with open(win_html_wsl, "w", encoding="utf-8") as f:
        f.write(HTML_CONTENT)
    win_html_arg = "file://" + win_html_wsl
    win_pdf_arg = win_pdf_wsl

cmd = [
    edge_exe,
    "--headless=new",
    "--disable-gpu",
    "--no-sandbox",
    "--no-pdf-header-footer",
    f"--print-to-pdf={win_pdf_arg}",
    win_html_arg,
]
print("Running Edge headless PDF render (v2 polished)...")
res = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
print("Return code:", res.returncode)

if os.path.exists(win_pdf_wsl) and os.path.getsize(win_pdf_wsl) > 10000:
    shutil.copyfile(win_pdf_wsl, out_pdf_wsl)
    shutil.rmtree(win_tmp_wsl, ignore_errors=True)
    print(f"SUCCESS: Generated {out_pdf_wsl} ({os.path.getsize(out_pdf_wsl):,} bytes)")
else:
    raise RuntimeError("PDF was not generated or is too small!")
