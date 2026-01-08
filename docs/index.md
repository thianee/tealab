---
layout: home

# 这里的数值会被脚本自动更新
tea_stats:
  avg_tds: 28.0
  total_count: 1
  last_update: "2026-01-08"
---

<div class="tea-dashboard">
  <div class="stat-card">
    <div class="label">平均冲泡 TDS</div>
    <div class="value">{{ $frontmatter.tea_stats.avg_tds }} <span class="unit">ppm</span></div>
  </div>
  <div class="stat-card">
    <div class="label">总计记录泡数</div>
    <div class="value">{{ $frontmatter.tea_stats.total_count }}</div>
  </div>
</div>

## 🧪 最近实验日志
(数据由 GitHub Actions 自动分析同步)

<style>
.tea-dashboard {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
  gap: 20px;
  margin: 40px 0;
}
.stat-card {
  background: var(--vp-c-bg-soft);
  border: 1px solid var(--vp-c-divider);
  border-radius: 16px;
  padding: 30px;
  text-align: center;
  transition: border-color 0.3s;
}
.stat-card:hover {
  border-color: var(--vp-c-brand);
}
.label {
  font-size: 0.9rem;
  color: var(--vp-c-text-2);
  margin-bottom: 10px;
  text-transform: uppercase;
  letter-spacing: 1px;
}
.value {
  font-size: 3rem;
  font-weight: 800;
  color: var(--vp-c-brand);
}
.unit {
  font-size: 1rem;
  color: var(--vp-c-text-3);
}
</style>
