# ========================
# 东莞制造业生产数据分析实战
# 功能：读取CSV + 清洗缺失值 + 筛选不良品 + 统计良品率 + 导出报表
# ========================
import pandas as pd

# 1. 读取CSV（已经改成你用的 production.csv）
print("=== 1. 读取生产数据 ===")
df = pd.read_csv("production.csv", encoding="utf-8")
print("原始数据：")
print(df)

# 2. 清洗缺失值
print("\n=== 2. 清洗缺失值 ===")
df_clean = df.dropna(subset=["生产状态"])
print("清洗后数据：")
print(df_clean)

# 3. 筛选不良品
print("\n=== 3. 筛选所有不良品 ===")
bad_products = df_clean[df_clean["生产状态"] == "不良品"]
print("不良品清单：")
print(bad_products)

# 4. 统计每日良品率
print("\n=== 4. 统计每日良品率 ===")
daily_total = df_clean.groupby("生产日期").size()
daily_good = df_clean[df_clean["生产状态"] == "良品"].groupby("生产日期").size()
daily_rate = (daily_good / daily_total * 100).round(2)

report = pd.DataFrame({
    "总生产数": daily_total,
    "良品数": daily_good,
    "良品率(%)": daily_rate
})
print(report)

# 5. 导出报表
print("\n=== 5. 导出Excel报表 ===")
report.to_excel("每日良品率报表.xlsx", index=True)
bad_products.to_excel("不良品清单.xlsx", index=False)

print("✅ 报表导出完成！")