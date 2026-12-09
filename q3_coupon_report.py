# 測試一的原始資料：依固定公式建立；測試二只調整題目測試表指定的項目。
records = [
    {"id": f"{student_id}-R1", "visits": 40+S, "raw_orders": str(4+S%3)},
    {"id": f"{student_id}-R2", "visits": 20+S, "raw_orders": "0"},
    {"id": f"{student_id}-R3", "visits": 30+S, "raw_orders": ""},
    {"id": f"{student_id}-R4", "visits": 10+S, "raw_orders": None},
    {"id": f"{student_id}-R5", "visits": 10+S, "raw_orders": "-1"},
    {"id": f"{student_id}-R6", "visits": 2,    "raw_orders": "3"},
    {"id": f"{student_id}-R7", "visits": 0,    "raw_orders": "0"},
    {"id": f"{student_id}-R8", "visits": 10+S, "raw_orders": "2.5"},
    {"id": f"{student_id}-R9", "visits": 10+S, "raw_orders": str(2+S%2)},
]
for record in records:
    print(record)
{'id': 'D1481787-R1', 'visits': 827, 'raw_orders': '5'}
{'id': 'D1481787-R2', 'visits': 807, 'raw_orders': '0'}
{'id': 'D1481787-R3', 'visits': 817, 'raw_orders': ''}
{'id': 'D1481787-R4', 'visits': 797, 'raw_orders': None}
{'id': 'D1481787-R5', 'visits': 797, 'raw_orders': '-1'}
{'id': 'D1481787-R6', 'visits': 2, 'raw_orders': '3'}
{'id': 'D1481787-R7', 'visits': 0, 'raw_orders': '0'}
{'id': 'D1481787-R8', 'visits': 797, 'raw_orders': '2.5'}
{'id': 'D1481787-R9', 'visits': 797, 'raw_orders': '3'}
{
for record in records:
    if record["raw_orders"] is None:
        counts["缺漏"] += 1
        print(record["id"], "狀態: 缺漏")
        continue

    try:
        orders = int(record["raw_orders"])
    except ValueError:
        counts["格式錯誤"] += 1
        print(record["id"], "狀態: 格式錯誤")
        continue

    if orders < 0 or orders > record["visits"]:
        counts["範圍錯誤"] += 1
        print(record["id"], "狀態: 範圍錯誤")
        continue

    counts["有效"] += 1
    total_visits += record["visits"]
    total_orders += orders

    if record["visits"] == 0:
        rate = None
    else:
        rate = orders / record["visits"]

    print(
        record["id"],
        "狀態: 有效",
        "兌換次數:", orders,
        "單筆轉換率:", rate
    )

if total_visits == 0:
    overall_rate = None
else:
    overall_rate = total_orders / total_visits

print("四類筆數:", counts, "合計:", sum(counts.values()))
print("有效總到站人次:", total_visits)
print("有效總兌換次數:", total_orders)
print("加總轉換率:", overall_rate)
D1481787-R1 狀態: 有效 兌換次數: 5 單筆轉換率: 0.006045949214026602
D1481787-R2 狀態: 有效 兌換次數: 0 單筆轉換率: 0.0
D1481787-R3 狀態: 格式錯誤
D1481787-R4 狀態: 缺漏
D1481787-R5 狀態: 範圍錯誤
D1481787-R6 狀態: 有效 兌換次數: 3 單筆轉換率: 1.0
D1481787-R7 狀態: 有效 兌換次數: 0 單筆轉換率: None
D1481787-R8 狀態: 格式錯誤
D1481787-R9 狀態: 有效 兌換次數: 3 單筆轉換率: 0.0037641154328732747
四類筆數: {'有效': 5, '缺漏': 1, '格式錯誤': 2, '範圍錯誤': 1} 合計: 9
有效總到站人次: 2434
有效總兌換次數: 11
加總轉換率: 0.0045193097781429745

counts = {"有效": 0, "缺漏": 0, "格式錯誤": 0, "範圍錯誤": 0}
total_visits = 0
total_orders = 0

for record in records:
    if record["raw_orders"] is None:
        counts["缺漏"] += 1
        print(record["id"], "狀態: 缺漏")
        continue

    try:
        orders = int(record["raw_orders"])
    except ValueError:
        counts["格式錯誤"] += 1
        print(record["id"], "狀態: 格式錯誤")
        continue

    if orders < 0 or orders > record["visits"]:
        counts["範圍錯誤"] += 1
        print(record["id"], "狀態: 範圍錯誤")
        continue

    counts["有效"] += 1
    total_visits += record["visits"]
    total_orders += orders

    if record["visits"] == 0:
        rate = None
    else:
        rate = orders / record["visits"]

    print(
        record["id"],
        "狀態: 有效",
        "兌換次數:", orders,
        "單筆轉換率:", rate
    )

if total_visits == 0:
    overall_rate = None
else:
    overall_rate = total_orders / total_visits

print("四類筆數:", counts, "合計:", sum(counts.values()))
print("有效總到站人次:", total_visits)
print("有效總兌換次數:", total_orders)
print("加總轉換率:", overall_rate)
D1481787-R1 狀態: 有效 兌換次數: 5 單筆轉換率: 0.006045949214026602
D1481787-R2 狀態: 有效 兌換次數: 0 單筆轉換率: 0.0
D1481787-R3 狀態: 格式錯誤
D1481787-R4 狀態: 缺漏
D1481787-R5 狀態: 範圍錯誤
D1481787-R6 狀態: 有效 兌換次數: 3 單筆轉換率: 1.0
D1481787-R7 狀態: 有效 兌換次數: 0 單筆轉換率: None
D1481787-R8 狀態: 格式錯誤
D1481787-R9 狀態: 有效 兌換次數: 3 單筆轉換率: 0.0037641154328732747
四類筆數: {'有效': 5, '缺漏': 1, '格式錯誤': 2, '範圍錯誤': 1} 合計: 9
有效總到站人次: 2434
有效總兌換次數: 11
加總轉換率: 0.0045193097781429745