import pandas as pd

# 读取CSV文件
df = pd.read_csv('2025JCRIMPACTFACTORS.csv')
warning_df = pd.read_csv('warning.csv')
l1_df = pd.read_csv('level_1.csv')
l2_df = pd.read_csv('level_2.csv')


# 获取需要排除的期刊名称列表
exclude_journals = [name.upper() for name in warning_df['Journal Name'].dropna().tolist()]
exclude_l1_journals = [name.upper() for name in l1_df['Journal Name'].dropna().tolist()]
exclude_l2_journals = [name.upper() for name in l2_df['Journal Name'].dropna().tolist()]

# 筛选条件：JIF Quartile为Q1或Q2，且5-Year JIF大于4
filtered_df = df[
    (df['JIF Quartile'].isin(['Q1', 'Q2'])) & 
    (pd.to_numeric(df['5-Year JIF'], errors='coerce') > 4) &
    (pd.to_numeric(df['JIF'], errors='coerce') > 4) &
    (pd.to_numeric(df['Total Articles'], errors='coerce') > 50) &
    (~df['Journal Name'].str.upper().isin(exclude_journals)) &
    (~df['Journal Name'].str.upper().isin(exclude_l1_journals)) &
    (~df['Journal Name'].str.upper().isin(exclude_l2_journals))
]

# 按学科关键词筛选
keywords = ['ENGINEERING', 'PHYSICS', 'MATERIALS', 'CHEMISTRY', 'BIOLOGY', 
           'HEAT', 'CELL', 'ENERGY', 'COMPUTER SCIENCE', 'MECHANICS', 'ROBOTICS', 'MATHEMATICS']

# 创建一个空的DataFrame来存储所有符合条件的结果
all_filtered_journals = pd.DataFrame()

for keyword in keywords:
    keyword_journals = filtered_df[filtered_df['Category'].str.contains(keyword, case=False, na=False)]
    all_filtered_journals = pd.concat([all_filtered_journals, keyword_journals], ignore_index=True)

# 去除重复行（可能某个期刊属于多个关键词对应的学科）
all_filtered_journals = all_filtered_journals.drop_duplicates()

# 按每个关键词分别显示结果
for keyword in keywords:
    keyword_journals = all_filtered_journals[all_filtered_journals['Category'].str.contains(keyword, case=False, na=False)]
    print(f"\n符合Q1/Q2且5-Year JIF>4的{keyword}相关期刊:")
    print(keyword_journals[['Rank', 'Journal Name', 'Category', 'JIF Quartile', '5-Year JIF']])

# 打印总体筛选结果
print(f"\n总共筛选出 {len(all_filtered_journals)} 个符合条件的期刊:")
print(all_filtered_journals[['Rank', 'Journal Name', 'Category', 'JIF Quartile', '5-Year JIF']])

# 导出完整结果到CSV文件，保持原始数据格式
all_filtered_journals = all_filtered_journals.sort_values('Rank', ascending=True).reset_index(drop=True)
all_filtered_journals.to_csv('filtered_journals_Q1Q2_JIFgt4.csv', index=False)
print(f"\n结果已保存到 'filtered_journals_Q1Q2_JIFgt4.csv'")