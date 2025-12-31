# import requests
# from datetime import datetime
# from recommands.models import DepositProduct
# from django.conf import settings

# RECOMMAND_API_URL = "http://apis.data.go.kr/B190030/GetDepositProductInfoService"  # 실제 API URL로 교체



# def fetch_and_save_deposits():
#     params = {
#         "ServiceKey": settings.DEPOSIT_API_KEY2,
#         "pageNo": 1,
#         "numOfRows": 100,
#         "sBseDt": "20240101",
#         "eBseDt": "20241231",
#         "resultType": "json",
#     }

#     # resultType 제거
#     params.pop("resultType", None)


#     response = requests.get(RECOMMAND_API_URL, params=params)
#     print("ㅇㅇㅇ:", response.text)

#     print(response.url)
#     print("DEPOSIT_API_KEY:", settings.DEPOSIT_API_KEY2)

#     response.raise_for_status()

#     data = response.json()
#     items = data["response"]["body"]["items"]["item"]

#     for item in items:
#         base_date = datetime.strptime(item["bseDt"], "%Y%m%d").date()
#         DepositProduct.objects.update_or_create(
#             bse_dt=base_date,
#             prd_nm=item["prdNm"],
#             defaults={
#                 "prd_otl": item.get("prdOtl", ""),
#                 "jin_tgt_cone": item.get("jinTgtCone", ""),
#                 "prd_jin_ppo": item.get("prdJinPpo", ""),
#                 "prd_jin_chn_cone": item.get("prdJinChnCone", ""),
#                 "hit_irt_cnd_cone": item.get("hitIrtCndCone", ""),
#                 "prd_jin_trm_cone": item.get("prdJinTrmCone", ""),
#             }
#         )
