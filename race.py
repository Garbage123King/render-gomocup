import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import re

# 1. 原始数据 (已根据你的输入整理)
raw_rank_data = {
    "2000": {1: "PISQ5", 2: "PISQ4", 3: "PISQ3", 4: "BRUTEFOR", 5: "HRUBA_SILA", 6: "CURNPIS", 7: "DEEP_BLUE"},
    "2001": {1: "PISQ5", 2: "MENTAT", 3: "LEONARDO", 4: "TRUNKAT", 5: "DEEP_BLUE", 6: "CURNPIS", 7: "AI016"},
    "2002": {1: "TRUNK", 2: "KRYSA", 3: "XMENT", 4: "PISQ5", 5: "BRUTE", 6: "AI620", 7: "LEON", 8: "AI1000", 9: "CURNPIS"},
    "2003": {1: "SVINE", 2: "HEWER", 3: "TRUNK", 4: "KRYSA", 5: "QMENT", 6: "PUSKVOR", 7: "PISQ5", 8: "LEON", 9: "PISQ6", 10: "BRUTE", 11: "BEN", 12: "AI1000", 13: "CURNPIS", 14: "AI620"},
    "2004": {1: "SVINE2", 2: "GORO", 3: "BESTMOVE", 4: "HEWER2", 5: "TRUNK", 6: "NOESIS", 7: "PUSKVOR", 8: "KRYSA", 9: "QMENT5", 10: "PISQ7", 11: "PISQ5", 12: "LEON", 13: "BEN", 14: "AI1000", 15: "CURNPIS"},
    "2005": {1: "GORO", 2: "SWINE", 3: "PELA", 4: "BESTMOVE", 5: "HGARDEN", 6: "BETA", 7: "G_MOTOR", 8: "KANEC", 9: "QMENTAT6"},
    "2006": {1: "GORO2005", 2: "TITO", 3: "HGARDEN", 4: "PELA", 5: "SWINE", 6: "KANEC", 7: "BESTMOVE", 8: "NOESIS", 9: "QMENTAT6"},
    "2007": {1: "TITO", 2: "HGARDEN", 3: "SWINE", 4: "GORO2007", 5: "ONIX", 6: "PELA", 7: "KANEC", 8: "G_MOTOR", 9: "PECUCHET", 10: "BESTMOVE", 11: "NOESIS", 12: "TRUNKAT"},
    "2008": {1: "TITO", 2: "ONIX", 3: "HGARDEN07", 4: "HEWER", 5: "HFM", 6: "SWINE", 7: "PELA", 8: "KANEC", 9: "G_MOTOR", 10: "JUDE", 11: "BESTMOVE", 12: "PECUCHET"},
    "2009": {1: "GORO2009", 2: "ONIX", 3: "HGARDEN07", 4: "HEWER", 5: "TITO", 6: "PELA", 7: "SWINE", 8: "KANEC", 9: "HFM"},
    "2010": {1: "GORO2010", 2: "TITO2010", 3: "ONIX2010", 4: "HGARDEN07", 5: "HEWER2010", 6: "PELA", 7: "SWINE2010", 8: "KANEC", 9: "HFM2010"},
    "2011": {1: "TITO2010", 2: "H6", 3: "SWINE2011", 4: "GORO2011", 5: "ONIX2010", 6: "HEWER2010", 7: "YIXIN2011", 8: "HGARDEN07", 9: "PELA", 10: "GMOTOR2011"},
    "2012": {1: "YIXIN12", 2: "RENJUSOLVER", 3: "HEWER12", 4: "TITO10", 5: "SWINE11", 6: "HGARDEN07", 7: "GORO2012", 8: "GMOTOR11"},
    "2013": {1: "YIXIN13", 2: "TITO2010", 3: "RENJUSOLVER", 4: "HEWER12", 5: "GORO2013", 6: "HGARDEN07", 7: "SWINE13", 8: "GMOTOR2011", 9: "PELA"},
    "2014": {1: "YIXIN2014", 2: "RENJUSOLVER", 3: "HEWER2014", 4: "TITO2014", 5: "SWINE2014", 6: "HGARDEN07", 7: "GORO2014", 8: "PELA", 9: "GMOTOR11", 10: "SLOWRENJU2014"},
    "2015": {1: "YIXIN15", 2: "RENJUSOLVER", 3: "TITO2014", 4: "GORO15", 5: "SWINE15", 6: "HGARDEN07", 7: "HEWER15", 8: "ACEPELA15", 9: "GMOTOR2011", 10: "SLOWRENJU15", 11: "PELA", 12: "HIGHFIVE"},
    "2016": {1: "YIXIN16", 2: "RENJUSOLVER.F", 3: "SLOWRENJU16", 4: "TITO14", 5: "GORO16", 6: "HEWER15", 7: "ONIX16", 8: "SWINE15", 9: "HGARDEN07", 10: "CARBON", 11: "GMOTOR11", 12: "PELA16", 13: "CHIS", 14: "KANEC09"},
    "2017": {1: "YIXIN17", 2: "RENJUSOLVER.F", 3: "GORO17", 4: "SLOWRENJU17", 5: "TITO14", 6: "HEWER15", 7: "ONIX16", 8: "SWINE17", 9: "CARBON17", 10: "WINE", 11: "EMBRYO", 12: "WHOSE", 13: "PELA17", 14: "GMOTOR11", 15: "CHIS17", 16: "ZETOR17"},
    "2018": {1: "YIXIN18", 2: "EMBRYO18", 3: "GORO18", 4: "RAPFI", 5: "WINE18", 6: "TITO14", 7: "SLOWRENJU18", 8: "ALPHAGOMOKU.MK", 9: "RE NJUSOLVER.F", 10: "HEWER18", 11: "ONIX16", 12: "WHOSE18", 13: "SWINE17", 14: "GOFIVE", 15: "CARBON17", 16: "DEEPFIRE"},
    "2019": {1: "EMBRYO19.F", 2: "RAPFI19", 3: "YIXIN18", 4: "STARDUST", 5: "ALPHAGOMOKU.MK19.F", 6: "WULIN", 7: "WINE18", 8: "SLOWRENJU19", 9: "HEWER18", 10: "XOXO19", 11: "RE NJUSOLVER.F", 12: "DEEPFIRE19", 13: "WHOSE19", 14: "TITO14", 15: "ONIX16", 16: "SWINE17"},
    "2020": {1: "EMBRYO20.F", 2: "RAPFI19", 3: "YIXIN18", 4: "PENTAZEN20.20", 5: "ALPHAGOMOKU.MK20", 6: "XOXO20.F", 7: "WINE18", 8: "STARDUST", 9: "RE NJUSOLVER.F", 10: "SLOWRENJU20", 11: "HEWER18", 12: "TITO14", 13: "WHOSE19", 14: "DEEPFIRE19", 15: "SWINE17", 16: "GOFIVE"},
    "2021": {1: "EMBRYO21.F", 2: "BARBAKAN", 3: "KATAGOMO21.F", 4: "RAPFI21", 5: "YIXIN18", 6: "ALPHAGOMOKU.MK21", 7: "PENTAZEN21.20", 8: "XOXO21.F", 9: "STARDUST", 10: "RE NJUSOLVER.F", 11: "WINE18", 12: "WHOSE19"},
    "2022": {1: "RAPFI22", 2: "KATAGOMO21.F", 3: "BARBAKAN", 4: "EMBRYO22", 5: "ALPHAGOMOKU.MK22", 6: "YIXIN18", 7: "PENTAZEN21.20", 8: "STARDUST", 9: "XOXO21.F", 10: "RE NJUSOLVER.F", 11: "WINE18", 12: "HEWER18", 13: "SLOWRENJU20", 14: "TITO14"},
    "2023": {1: "RAPFI23", 2: "BARBAKAN", 3: "ALPHAGOMOKU.MK23", 4: "KATAGOMO21.F", 5: "YIXIN18", 6: "EMBRYO23", 7: "PENTAZEN21.20", 8: "STARDUST", 9: "XOXO21.F", 10: "WINE18", 11: "SLOWRENJU20", 12: "JAX", 13: "HEWER18", 14: "WHOSE19", 15: "TITO14", 16: "RE NJUSOLVER.F"},
    "2024": {1: "RAPFI24", 2: "BARBAKAN", 3: "ALPHAGOMOKU.MK24", 4: "KATAGOMO21.F", 5: "JAX24", 6: "EMBRYO24", 7: "YIXIN18", 8: "PENTAZEN21.20", 9: "XOXO21.F", 10: "WINE18", 11: "STARDUST", 12: "SLOWRENJU20", 13: "HEWER18", 14: "TITO14", 15: "WHOSE19", 16: "DEEPFIRE19"},
    "2025": {1: "RAPFI25", 2: "ALPHAGOMOKU.MK25", 3: "JAX25", 4: "BARBAKAN", 5: "KATAGOMO21.F", 6: "EMBRYO25", 7: "YIXIN18", 8: "PENTAZEN21.20", 9: "STARDUST", 10: "XOXO21.F", 11: "WINE18", 12: "SLOWRENJU20", 13: "HEWER18", 14: "TITO14", 15: "WHOSE19", 16: "DEEPFIRE19"}
}

# --- 数据预处理 ---
def get_base_name(name):
    name = name.replace(" ", "")
    match = re.match(r'^([a-zA-Z_]+)', name)
    if match:
        base = match.group(1).rstrip('_')
        mapping = {"RENJUSOLVER": "RENJU", "RE": "RENJU", "GMOTOR": "G_MOTOR", "KATAGOMO": "KATAGOMO"}
        return mapping.get(base, base)
    return name

# 建立系列映射
base_to_display = {}
for year_data in raw_rank_data.values():
    for full in year_data.values():
        base = get_base_name(full)
        if base not in base_to_display or len(full) > len(base_to_display[base]):
            base_to_display[base] = full

# 构造核心 DataFrame
years = sorted([int(k) for k in raw_rank_data.keys()])
all_bases = list(base_to_display.keys())
data = []
for yr in years:
    curr = {get_base_name(v): r for r, v in raw_rank_data[str(yr)].items()}
    row = [21 - curr.get(b, 21) for b in all_bases]
    data.append(row)

df = pd.DataFrame(data, index=years, columns=all_bases)

# --- 插值处理 (丝滑效果) ---
#放慢：降低fps，增高steps_per_year；加速：提高fps，降低steps_per_year
fps = 24 # FPS 越低，每一帧停留的时间就越长。
steps_per_year = 60 # 帧数越多，每两年间的移动过程就越慢、越丝滑
new_index = []
for i in range(len(years)-1):
    for j in range(steps_per_year):
        new_index.append(years[i] + j/steps_per_year)
new_index.append(years[-1])
df_smooth = df.reindex(new_index).interpolate(method='linear')

# --- 绘图逻辑 (修改部分：自定义高对比度颜色) ---

fig, ax = plt.subplots(figsize=(12, 7)) # 稍微调大一点画布，更清晰

# 1. 手动定义一个包含 20 种鲜艳、高对比度颜色的列表
# 这些颜色选自 Tableau 和其他著名的高对比度色板
distinct_colors = [
    '#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd', # 蓝、橙、绿、红、紫
    '#8c564b', '#e377c2', '#7f7f7f', '#bcbd22', '#17becf', # 棕、粉、灰、黄绿、青
    '#aec7e8', '#ffbb78', '#98df8a', '#ff9896', '#c5b0d5', # 淡蓝、淡橙、淡绿、淡红、淡紫
    '#c49c94', '#f7b6d2', '#c7c7c7', '#dbdb8d', '#9edae5'  # 淡棕、淡粉、淡灰、淡黄绿、淡青
]

# 2. 将这些颜色映射到所有的 Base AI 家族上
# 如果家族数量超过 20 个，它会自动循环使用列表中的颜色
num_bases = len(all_bases)
color_cycle = distinct_colors * (num_bases // len(distinct_colors) + 1)
base_color_map = dict(zip(all_bases, color_cycle[:num_bases]))

def update(frame_idx):
    ax.clear()
    year_val = df_smooth.index[frame_idx]
    
    # 获取当前帧的前10名，按分数从低到高排序（Matplotlib barh 从下往上画）
    row = df_smooth.iloc[frame_idx].sort_values(ascending=True).tail(10)
    
    # 3. 确保只给分数大于 0 的条形赋予颜色
    # 如果分数是 0，说明没进前10，用白色透明隐藏它
    bar_colors = []
    for base in row.index:
        if row[base] > 0.1: # 留一点微小的容差
            bar_colors.append(base_color_map[base])
        else:
            bar_colors.append((0,0,0,0)) # 完全透明

    # 绘制横向条形图
    bars = ax.barh(range(len(row)), row.values, color=bar_colors)
    
    # 4. 美化坐标轴和标签
    # 左侧显示清洗后的系列全名 (如 YIXIN2018)
    ytick_labels = []
    for base in row.index:
        if row[base] > 0.1:
            ytick_labels.append(base_to_display[base])
        else:
            ytick_labels.append("") # 分数为0时不显示名字

    ax.set_yticks(range(len(row)))
    ax.set_yticklabels(ytick_labels, fontsize=11, fontweight='bold', family='sans-serif')
    
    # 动态标题，显示年份
    ax.set_title(f"Gomocup Tournament - {int(year_val)}", fontsize=20, fontweight='bold', pad=20)
    
    # 去掉不必要的装饰，让画面更干净
    ax.xaxis.set_visible(False) # 隐藏 X轴数字，因为我们关注的是排名变化
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['bottom'].set_visible(False)
    ax.spines['left'].set_visible(False)
    
    # 5. 在条形图末尾添加全名标注 (满足你要求在棒子上标注具体全名)
    # 调整文字位置和对齐方式，使其看起来更专业
    for i, (base, val) in enumerate(zip(row.index, row.values)):
        if val > 1.0: # 分数太低时不标注，避免重叠
            # 将文字放在条形末尾的内部（ha='right'）或外部（ha='left'）
            # 这里选择放在外部，稍微偏离一点点
            ax.text(val + 0.3, i, 
                    base_to_display[base], 
                    va='center', ha='left',
                    fontsize=10, fontweight='normal',
                    family='sans-serif',
                    bbox=dict(facecolor='white', alpha=0.6, edgecolor='none', pad=1)) # 加个半透明底色，防止重叠时看不清

# --- 保存代码保持不变 ---

print("正在生成视频 (原生动画模式)...")
ani = animation.FuncAnimation(fig, update, frames=len(df_smooth), interval=1000/fps)

# 保存
try:
    # 尝试用 ffmpeg 保存，如果没装，会报错。
    ani.save('gomoku_race_native.mp4', writer='ffmpeg', fps=fps)
    print("生成成功！请查看 gomoku_race_native.mp4")
except:
    print("未检测到 ffmpeg，尝试保存为 GIF...")
    ani.save('gomoku_race_native.gif', writer='pillow', fps=fps)
    print("生成成功！请查看 gomoku_race_native.gif")

plt.close()