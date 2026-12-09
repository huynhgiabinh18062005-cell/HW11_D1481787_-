# 測試一的原始資料：依固定公式建立；測試二只調整題目測試表指定的項目。
N = 100 + S
CPA_LIMIT = 80 + S
CTR_MIN = 0.02
ads = [
    {"id": f"{student_id}-A", "impressions": 0,       "clicks": 0,     "spend": 0,                 "orders": 0},
    {"id": f"{student_id}-B", "impressions": 100*N,   "clicks": 2*N,   "spend": CPA_LIMIT,         "orders": 0},
    {"id": f"{student_id}-C", "impressions": 100*N,   "clicks": 2*N,   "spend": 2*CPA_LIMIT,       "orders": 2},
    {"id": f"{student_id}-D", "impressions": 100*N,   "clicks": N*(1+S%2), "spend": CPA_LIMIT,                    "orders": 2},
    {"id": f"{student_id}-E", "impressions": 100*N,   "clicks": 3*N,       "spend": 2*CPA_LIMIT + 2*(S%3-1),       "orders": 2},
]
print("門檻", CTR_MIN, CPA_LIMIT)
for ad in ads:
    print(ad)
門檻 0.02 867
{'id': 'D1481787-A', 'impressions': 0, 'clicks': 0, 'spend': 0, 'orders': 0}
{'id': 'D1481787-B', 'impressions': 88700, 'clicks': 1774, 'spend': 867, 'orders': 0}
{'id': 'D1481787-C', 'impressions': 88700, 'clicks': 1774, 'spend': 1734, 'orders': 2}
{'id': 'D1481787-D', 'impressions': 88700, 'clicks': 1774, 'spend': 867, 'orders': 2}
{'id': 'D1481787-E', 'impressions': 88700, 'clicks': 2661, 'spend': 1734, 'orders': 2}
print("學號", student_id, "測試一", "CTR門檻", CTR_MIN, "CPA門檻", CPA_LIMIT)

for ad in ads:
    if ad["impressions"] == 0:
        ctr = None
    else:
        ctr = ad["clicks"] / ad["impressions"]

    if ad["orders"] == 0:
        cpa = None
    else:
        cpa = ad["spend"] / ad["orders"]

    if ad["impressions"] == 0:
        decision = "尚無曝光"
    elif ctr >= CTR_MIN and (ad["orders"] > 0 and cpa <= CPA_LIMIT):
        decision = "加碼"
    elif ctr >= CTR_MIN:
        decision = "改落地頁"
    else:
        decision = "換素材"

    print(ad["id"], "CTR:", ctr, "CPA:", cpa, "決策:", decision)
學號 D1481787 測試一 CTR門檻 0.025 CPA門檻 867
D1481787-A CTR: None CPA: None 決策: 尚無曝光
D1481787-B CTR: 0.02 CPA: None 決策: 換素材
D1481787-C CTR: 0.02 CPA: 867.0 決策: 換素材
D1481787-D CTR: 0.02 CPA: 433.5 決策: 換素材
D1481787-E CTR: 0.03 CPA: 867.0 決策: 加碼CTR_MIN = 0.025
print("學號", student_id, "測試二", "CTR門檻", CTR_MIN, "CPA門檻", CPA_LIMIT)
# TODO：貼上測試一的完整解題流程，執行並保留輸出。
學號 D1481787 測試二 CTR門檻 0.025 CPA門檻 867
N = 100 + S
CPA_LIMIT = 80 + S
CTR_MIN = 0.025

ads = [
    {"id": f"{student_id}-A", "impressions": 0, "clicks": 0, "spend": 0, "orders": 0},
    {"id": f"{student_id}-B", "impressions": 100*N, "clicks": 2*N, "spend": CPA_LIMIT, "orders": 0},
    {"id": f"{student_id}-C", "impressions": 100*N, "clicks": 2*N, "spend": 2*CPA_LIMIT, "orders": 2},
    {"id": f"{student_id}-D", "impressions": 100*N, "clicks": N*(1+S%2), "spend": CPA_LIMIT, "orders": 2},
    {"id": f"{student_id}-E", "impressions": 100*N, "clicks": 3*N, "spend": 2*CPA_LIMIT + 2*(S%3-1), "orders": 2},
]

print("學號", student_id, "測試二", "CTR門檻", CTR_MIN, "CPA門檻", CPA_LIMIT)

for ad in ads:
    if ad["impressions"] == 0:
        ctr = None
    else:
        ctr = ad["clicks"] / ad["impressions"]

    if ad["orders"] == 0:
        cpa = None
    else:
        cpa = ad["spend"] / ad["orders"]

    if ad["impressions"] == 0:
        decision = "尚無曝光"
    elif ctr >= CTR_MIN and (ad["orders"] > 0 and cpa <= CPA_LIMIT):
        decision = "加碼"
    elif ctr >= CTR_MIN:
        decision = "改落地頁"
    else:
        decision = "換素材"

    print(ad["id"], "CTR:", ctr, "CPA:", cpa, "決策:", decision)
學號 D1481787 測試二 CTR門檻 0.025 CPA門檻 867
D1481787-A CTR: None CPA: None 決策: 尚無曝光
D1481787-B CTR: 0.02 CPA: None 決策: 換素材
D1481787-C CTR: 0.02 CPA: 867.0 決策: 換素材
D1481787-D CTR: 0.02 CPA: 433.5 決策: 換素材
D1481787-E CTR: 0.03 CPA: 867.0 決策: 加碼