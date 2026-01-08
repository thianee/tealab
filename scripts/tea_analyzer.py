import os
import yaml
import re
from datetime import datetime

def analyze():
    log_dir = 'docs/logs'
    index_path = 'docs/index.md'
    
    tds_values = []
    count = 0

    # 扫描所有日志文件
    if os.path.exists(log_dir):
        for f in os.listdir(log_dir):
            if f.endswith('.md') and f != 'template.md':
                count += 1
                with open(os.path.join(log_dir, f), 'r', encoding='utf-8') as file:
                    content = file.read()
                    # 提取 YAML Frontmatter
                    match = re.search(r'^---\s+(.*?)\s+---', content, re.DOTALL)
                    if match:
                        data = yaml.safe_load(match.group(1))
                        if 'stats' in data and 'tds' in data['stats']:
                            tds_values.append(data['stats']['tds'])

    avg_tds = sum(tds_values) / len(tds_values) if tds_values else 0.0

    # 更新 index.md
    if os.path.exists(index_path):
        with open(index_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        
        new_lines = []
        for line in lines:
            if 'avg_tds:' in line:
                new_lines.append(f'  avg_tds: {avg_tds:.1f}\n')
            elif 'total_count:' in line:
                new_lines.append(f'  total_count: {count}\n')
            elif 'last_update:' in line:
                new_lines.append(f'  last_update: "{datetime.now().strftime("%Y-%m-%d")}"\n')
            else:
                new_lines.append(line)
        
        with open(index_path, 'w', encoding='utf-8') as f:
            f.writelines(new_lines)
            
    print(f"✅ 分析完成: 发现 {count} 篇记录, 平均 TDS: {avg_tds:.1f}")

if __name__ == "__main__":
    analyze()
