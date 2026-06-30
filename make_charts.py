import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns

df = pd.read_csv('/home/claude/task2/superstore_sales.csv')
df['Order_Date'] = pd.to_datetime(df['Order_Date'])

plt.rcParams['font.family'] = 'DejaVu Sans'
NAVY = '#1F3864'
ACCENT = '#2E75B6'
RED = '#C0504D'
GREEN = '#548235'
GRAY = '#D9D9D9'

sns.set_style("white")

# ── CHART 1: Monthly Sales Trend (Line) ──
monthly = df.groupby(df['Order_Date'].dt.to_period('M')).agg(Sales=('Sales','sum'), Profit=('Profit','sum')).reset_index()
monthly['Order_Date'] = monthly['Order_Date'].dt.to_timestamp()

fig, ax = plt.subplots(figsize=(10,5))
ax.plot(monthly['Order_Date'], monthly['Sales'], color=NAVY, linewidth=2.5, label='Sales')
ax.fill_between(monthly['Order_Date'], monthly['Sales'], color=NAVY, alpha=0.08)
ax.set_title('Monthly Sales Show Strong Seasonal Volatility', fontsize=15, fontweight='bold', color=NAVY, pad=15)
ax.set_ylabel('Monthly Sales ($)')
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'${x/1000:.0f}K'))
ax.spines[['top','right']].set_visible(False)
ax.grid(axis='y', alpha=0.3)
peak = monthly.loc[monthly['Sales'].idxmax()]
ax.annotate(f"Peak: ${peak['Sales']/1000:.0f}K", xy=(peak['Order_Date'], peak['Sales']),
            xytext=(10,15), textcoords='offset points', fontsize=10, color=RED, fontweight='bold',
            arrowprops=dict(arrowstyle='->', color=RED))
plt.tight_layout()
plt.savefig('/home/claude/task2/charts/01_sales_trend.png', dpi=150)
plt.close()

# ── CHART 2: Profit by Category (Bar) — key insight: Furniture underperforms ──
cat_profit = df.groupby('Category').agg(Sales=('Sales','sum'), Profit=('Profit','sum')).reset_index().sort_values('Profit')
colors = [RED if p < cat_profit['Profit'].median()*0.5 else ACCENT for p in cat_profit['Profit']]
colors = [RED if cat=='Furniture' else ACCENT for cat in cat_profit['Category']]

fig, ax = plt.subplots(figsize=(9,5))
bars = ax.barh(cat_profit['Category'], cat_profit['Profit'], color=colors)
ax.set_title('Furniture Drags Down Overall Profitability', fontsize=15, fontweight='bold', color=NAVY, pad=15)
ax.set_xlabel('Total Profit ($)')
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'${x/1000:.0f}K'))
ax.set_xlim(cat_profit['Profit'].min()-25000, cat_profit['Profit'].max()+15000)
ax.spines[['top','right']].set_visible(False)
ax.grid(axis='x', alpha=0.3)
for bar, val in zip(bars, cat_profit['Profit']):
    offset = 2500 if val>=0 else -2500
    ax.text(val + offset, bar.get_y()+bar.get_height()/2, f'${val/1000:.0f}K',
            va='center', ha='left' if val>=0 else 'right', fontsize=10, fontweight='bold')
plt.tight_layout()
plt.savefig('/home/claude/task2/charts/02_profit_by_category.png', dpi=150)
plt.close()

# ── CHART 3: Discount vs Profit (Scatter) — key insight: high discounts kill profit ──
fig, ax = plt.subplots(figsize=(9,5.5))
scat = ax.scatter(df['Discount'], df['Profit'], c=df['Profit'], cmap='RdYlGn', alpha=0.5, s=25, vmin=-300, vmax=300)
ax.axhline(0, color='black', linewidth=0.8, linestyle='--')
ax.set_title('Discounts Above 20% Frequently Erase Profit', fontsize=15, fontweight='bold', color=NAVY, pad=15)
ax.set_xlabel('Discount Rate')
ax.set_ylabel('Profit ($)')
ax.xaxis.set_major_formatter(mticker.PercentFormatter(xmax=1))
ax.spines[['top','right']].set_visible(False)
ax.grid(alpha=0.3)
ax.axvspan(0.2, 0.55, color=RED, alpha=0.06)
ax.text(0.35, ax.get_ylim()[1]*0.85, 'High-discount\nzone', color=RED, fontsize=10, ha='center', fontweight='bold')
plt.tight_layout()
plt.savefig('/home/claude/task2/charts/03_discount_vs_profit.png', dpi=150)
plt.close()

# ── CHART 4: Sales by Region (Bar) ──
reg = df.groupby('Region').agg(Sales=('Sales','sum')).reset_index().sort_values('Sales', ascending=False)
fig, ax = plt.subplots(figsize=(8,5))
bars = ax.bar(reg['Region'], reg['Sales'], color=[NAVY if i==0 else ACCENT for i in range(len(reg))])
ax.set_title('East Region Leads in Total Sales', fontsize=15, fontweight='bold', color=NAVY, pad=15)
ax.set_ylabel('Total Sales ($)')
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'${x/1000:.0f}K'))
ax.spines[['top','right']].set_visible(False)
ax.grid(axis='y', alpha=0.3)
for bar, val in zip(bars, reg['Sales']):
    ax.text(bar.get_x()+bar.get_width()/2, val+5000, f'${val/1000:.0f}K', ha='center', fontsize=10, fontweight='bold')
plt.tight_layout()
plt.savefig('/home/claude/task2/charts/04_sales_by_region.png', dpi=150)
plt.close()

# ── CHART 5: Sub-Category Profit Heatmap by Region ──
pivot = df.pivot_table(index='Sub_Category', columns='Region', values='Profit', aggfunc='sum')
fig, ax = plt.subplots(figsize=(9,7))
sns.heatmap(pivot, annot=True, fmt=',.0f', cmap='RdYlGn', center=0, ax=ax, cbar_kws={'label':'Profit ($)'}, linewidths=0.5)
ax.set_title('Tables & Bookcases Are Loss-Makers Across Most Regions', fontsize=14, fontweight='bold', color=NAVY, pad=15)
ax.set_ylabel('')
ax.set_xlabel('')
plt.tight_layout()
plt.savefig('/home/claude/task2/charts/05_subcategory_heatmap.png', dpi=150)
plt.close()

# ── CHART 6: Segment share (donut, used sparingly per "avoid pie overuse" - one only) ──
seg = df.groupby('Segment').agg(Sales=('Sales','sum')).reset_index().sort_values('Sales', ascending=False)
fig, ax = plt.subplots(figsize=(7,7))
wedges, texts, autotexts = ax.pie(seg['Sales'], labels=seg['Segment'], autopct='%1.0f%%',
       colors=[NAVY, ACCENT, '#9DC3E6'], startangle=90, wedgeprops=dict(width=0.45, edgecolor='white'))
for t in autotexts:
    t.set_color('white'); t.set_fontweight('bold'); t.set_fontsize(11)
ax.set_title('Consumer Segment Drives Half of All Sales', fontsize=15, fontweight='bold', color=NAVY, pad=20)
plt.tight_layout()
plt.savefig('/home/claude/task2/charts/06_segment_share.png', dpi=150)
plt.close()

print("All 6 charts generated.")
