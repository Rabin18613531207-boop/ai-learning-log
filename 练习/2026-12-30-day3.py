# -*- coding: utf-8 -*-
"""
Day 3 · 2026-12-30 · 《Python 官方教程》第 4 章 · 控制流工具高频五件套
------------------------------
第 4 章内容很多，但真正常用的只有 5 个：
    if/elif/else → for + range → break/continue → def + return → 参数默认值
本脚本每"关"只练一个，全部跑在你自己那份工况 CSV 上。

跑法：C:\\python\\python.exe 2026-12-30-day3.py
练习：跑通后，把【练习位】三处改成自己的想法，重跑一次。
"""

import pandas as pd

数据文件 = r"C:\Users\Rabin\Desktop\AI转行学习\03-数据集\吊装工况示例.csv"
df = pd.read_csv(数据文件, encoding="utf-8-sig")
df["计算载荷"] = df["实际载荷"] * df["动载系数"]
df["利用率"] = df["计算载荷"] / df["额定载荷"]
print()


# ============ 关 1：range() + for ============
print("【关 1】range 与 for：生成数字序列，逐个处理")
for i in range(1, 6):                      # 1,2,3,4,5（含头不含尾）
    print(f"  {i} 的平方是 {i ** 2}")

# 【练习位 1】把 range(1, 6) 改成 range(1, 11)，看输出变成几行
print("把range(1,6) 改成range(1,11)")
for i in range(1,11):
    print(f"{i}的平方是{i**2}")


# ============ 关 2：break / continue ============
print("【关 2】break 停住、continue 跳过")
for _, 行 in df.iterrows():
    if 行["利用率"] < 0.9:
        continue                            # 合格的跳过，不往下走
    if 行["利用率"] > 1.0:
        print(f"  发现超载 {行['工况编号']}（{行['利用率']:.1%}）→ 立刻停止排查")
        break                               # 找到第一个超载就结束整个循环
    print(f"  接近上限 {行['工况编号']}（{行['利用率']:.1%}）→ 需审批")

# 【练习位 2】把 break 改成 continue，看脚本会输出几条
print("把break改成continue")
for _, 行 in df.iterrows():
    if 行["利用率"]< 0.9:
        continue
    if 行["利用率"]>1.0:
        print(f"  发现超载 {行['工况编号']}（{行['利用率']:.1%}）→ 立刻停止排查")
        continue
    print(f"  接近上限 {行['工况编号']}（{行['利用率']:.1%}）→ 需审批")


# ============ 关 3：for 的 else（知道即可，但很好用）============
print("【关 3】循环的 else：只有循环没被 break 打断时才执行")

def 有超载吗(利用率列表):
    for u in 利用率列表:
        if u > 1.0:
            print(f"  发现超载 {u:.1%} → 中止检查")
            break
    else:                                   # 注意：else 和 for 对齐，不是和 if 对齐
        print("  全部合格，没有超载")

有超载吗([0.51, 0.88, 0.95])                # 会走 else
有超载吗([0.51, 1.15, 0.95])                # 会 break，else 不执行

# 【练习位 3】给 有超载吗() 再加一个参数：阈值=1.0，把写死的 1.0 换成阈值
print()


# ============ 关 4：def + return + 参数默认值 ============
print("【关 4】函数：def 定义，return 交回结果，参数可以给默认值")

def 校核(额定载荷, 实际载荷, 动载系数=1.1):
    """返回 (计算载荷, 利用率, 结论)。动载系数不传时按 1.1 计算。"""
    计算 = 实际载荷 * 动载系数
    利用率 = 计算 / 额定载荷
    if 利用率 > 1.0:
        结论 = "超载"
    elif 利用率 >= 0.9:
        结论 = "接近上限"
    else:
        结论 = "合格"
    return 计算, 利用率, 结论

print("  只传两个参数（用默认 1.1）：", 校核(320, 286.5))
print("  三个位置参数：            ", 校核(320, 286.5, 1.35))
print("  关键字参数（更清楚）：    ", 校核(320, 286.5, 动载系数=1.35))
print("  函数说明文档：", 校核.__doc__.strip())


# ============ 关 5：函数 + 循环 = 真实干活 ============
print()
print("【关 5】拿函数跑整张表：这才是函数的意义")
结果 = []
for _, 行 in df.iterrows():
    _, 利用率, 结论 = 校核(行["额定载荷"], 行["实际载荷"], 行["动载系数"])
    结果.append(结论)
df["结论(函数版)"] = 结果
print(df[["工况编号", "利用率", "结论(函数版)"]].assign(
    利用率=lambda d: (d["利用率"] * 100).round(1).astype(str) + "%"
).to_string(index=False))


# ============ 附：lambda（知道就行）============
print()
print("【附加】lambda：临时的小函数，一行写完，常见于排序")
工况对 = [("GC-01", 0.985), ("GC-02", 1.051), ("GC-03", 1.158)]
按利用率降序 = sorted(工况对, key=lambda t: t[1], reverse=True)
print("  按利用率降序：", 按利用率降序)

print()
print("=" * 44)
print("第 4 章高频五件套已跑完：if/elif · for+range · break/continue · def+return · 默认参数")
print("剩下的循环else / pass / *args / lambda / match —— 先认识，不必现在会。")
