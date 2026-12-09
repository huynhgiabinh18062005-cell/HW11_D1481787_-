第二題｜再行銷邀請名單：預算不夠時，還要繼續看嗎？（18 分鐘／35 分）# 測試一的原始資料：依固定公式建立；測試二只調整題目測試表指定的項目。
BUDGET = 100 + S
MAX_SENDS = 3
candidates = [
    {"id": f"{student_id}-A", "cost": BUDGET//2,          "unsubscribed": False},
    {"id": f"{student_id}-A", "cost": BUDGET//2,          "unsubscribed": False},
    {"id": f"{student_id}-B", "cost": 1,                  "unsubscribed": True},
    {"id": f"{student_id}-C", "cost": BUDGET+1,           "unsubscribed": False},
    {"id": f"{student_id}-D", "cost": BUDGET-BUDGET//2,   "unsubscribed": False},
    {"id": f"{student_id}-E", "cost": 0,                  "unsubscribed": False},
    {"id": f"{student_id}-F", "cost": 1,                  "unsubscribed": False},
    {"id": f"{student_id}-G", "cost": 0,                  "unsubscribed": False},
]
print("預算", BUDGET, "人數上限", MAX_SENDS)
for number, person in enumerate(candidates, start=1):
    print(number, person)
預算 887 人數上限 3
1 {'id': 'D1481787-A', 'cost': 443, 'unsubscribed': False}
2 {'id': 'D1481787-A', 'cost': 443, 'unsubscribed': False}
3 {'id': 'D1481787-B', 'cost': 1, 'unsubscribed': True}
4 {'id': 'D1481787-C', 'cost': 888, 'unsubscribed': False}
5 {'id': 'D1481787-D', 'cost': 444, 'unsubscribed': False}
6 {'id': 'D1481787-E', 'cost': 0, 'unsubscribed': False}
7 {'id': 'D1481787-F', 'cost': 1, 'unsubscribed': False}
8 {'id': 'D1481787-G', 'cost': 0, 'unsubscribed': False}
print("學號", student_id, "測試一", "預算", BUDGET, "人數上限", MAX_SENDS)
# 作答格：補完 while 主體，保留下列初始化。
remaining = BUDGET
sent_ids = []
i = 0
checked = 0學號 D1481787 測試一 預算 887 人數上限 4
while i < len(candidates):
    if len(sent_ids) >= MAX_SENDS:
        break

    person = candidates[i]
    checked += 1
    i += 1

    if person["id"] in sent_ids:
        status = "重複"

    elif person["unsubscribed"]:
        status = "已退訂"

    elif person["cost"] > remaining:
        status = "預算不足"

    else:
        status = "已發送"
        remaining -= person["cost"]
        sent_ids.append(person["id"])

    print(
        person["id"],
        "狀態:", status,
        "剩餘預算:", remaining,
        "累計成功人數:", len(sent_ids)
    )

print("成功ID清單:", sent_ids)
print("總花費:", BUDGET - remaining)
print("剩餘預算:", remaining)
print("已檢查筆數:", checked)
print("未檢查筆數:", len(candidates) - checked)
D1481787-A 狀態: 已發送 剩餘預算: 444 累計成功人數: 1
D1481787-A 狀態: 重複 剩餘預算: 444 累計成功人數: 1
D1481787-B 狀態: 已退訂 剩餘預算: 444 累計成功人數: 1
D1481787-C 狀態: 預算不足 剩餘預算: 444 累計成功人數: 1
D1481787-D 狀態: 已發送 剩餘預算: 0 累計成功人數: 2
D1481787-E 狀態: 已發送 剩餘預算: 0 累計成功人數: 3
D1481787-F 狀態: 預算不足 剩餘預算: 0 累計成功人數: 3
D1481787-G 狀態: 已發送 剩餘預算: 0 累計成功人數: 4
成功ID清單: ['D1481787-A', 'D1481787-D', 'D1481787-E', 'D1481787-G']
總花費: 887
剩餘預算: 0
已檢查筆數: 8
未檢查筆數: 0D1481787-A 狀態: 已發送 剩餘預算: 444 累計成功人數: 1
remaining = BUDGET
sent_ids = []
i = 0
checked = 0

while i < len(candidates):
    if len(sent_ids) >= MAX_SENDS:
        break

    person = candidates[i]
    checked += 1
    i += 1

    if person["id"] in sent_ids:
        status = "重複"

    elif person["unsubscribed"]:
        status = "已退訂"

    elif person["cost"] > remaining:
        status = "預算不足"

    else:
        status = "已發送"
        remaining -= person["cost"]
        sent_ids.append(person["id"])

    print(
        person["id"],
        "狀態:", status,
        "剩餘預算:", remaining,
        "累計成功人數:", len(sent_ids)
    )

print("成功ID清單:", sent_ids)
print("總花費:", BUDGET - remaining)
print("剩餘預算:", remaining)
print("已檢查筆數:", checked)
print("未檢查筆數:", len(candidates) - checked)
records[5]["visits"] = 3
print("學號", student_id, "測試二", "R6設定", records[5])
# TODO：貼上測試一的完整解題流程，執行並保留輸出。

