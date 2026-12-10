import requests
import json
import time
from datetime import datetime

BASE_URL = "http://43.204.189.185:3000/api/recon"
HEADERS = {
    'x-api-key': 'TCPSERVERACCESS',
    'Content-Type': 'application/json'
}

POLL_INTERVAL = 10      # seconds between cron status checks
REQUEST_TIMEOUT = 30    # seconds before an API call is given up
START_INDEX = 0         # set to resume from a given batch number (0-based)
FAILED_FILE = "failed_batches.json"

VEHICLE_LIST = [
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL1PD4960",
      "DL1PD4844",
      "DL1PD4884",
      "DL1PD5536",
      "DL1PD4832",
      "DL51GD9659",
      "DL1PD5727",
      "DL51GD9576",
      "DL1PD9575",
      "DL51GD9099",
      "DL1PD5505",
      "DL1PD5992",
      "DL1PD5699",
      "DL1PD5761",
      "DL51GD3720"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL51GD9055",
      "DL1PD5984",
      "DL51GD2303",
      "DL51GD3136",
      "DL1PD8752",
      "DL51GD2321",
      "DL51GD3221",
      "DL1PD8947",
      "DL1PD6060",
      "DL1PD9966",
      "DL1PD5713",
      "DL51EV0851",
      "DL51GD9060",
      "DL51GD2378",
      "DL1PD5174"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL1PD5681",
      "DL51EV3655",
      "DL1PD4986",
      "DL51EV0830",
      "DL51EV1143",
      "DL1PD5704",
      "DL51GD9025",
      "DL1PD8973",
      "DL1PD5792",
      "DL1PD8337",
      "DL51EV3762",
      "DL1PD8344",
      "DL1PD6016",
      "DL51GD2235",
      "DL51EV3156"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL51GD9012",
      "DL1PD5221",
      "DL1PD4188",
      "DL51GD2604",
      "DL1PD4842",
      "DL1PD8270",
      "DL1PD5515",
      "DL1PD5734",
      "DL1PD8283",
      "DL1PD8903",
      "DL51EV0816",
      "DL51GD2546",
      "DL1PD5661",
      "DL1PD8528",
      "DL1PD5431"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL51GD0220",
      "DL1PD6019",
      "DL51GD9047",
      "DL51GD2258",
      "DL1PD9973",
      "DL51GD9089",
      "DL1PD5705",
      "DL1PD4851",
      "DL1PD6044",
      "DL1PE0589",
      "DL51GD9529",
      "DL1PD4856",
      "DL1PD6046",
      "DL1PD4664",
      "DL51GD8935"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL51EV9712",
      "DL1PD4803",
      "DL51EV9987",
      "DL51GD3329",
      "DL1PD5112",
      "DL51EV3645",
      "DL51EV3746",
      "DL1PD7247",
      "DL1PD5468",
      "DL1PD5880",
      "DL1PD8366",
      "DL1PD8865",
      "DL51EV2505",
      "DL1PD5553",
      "DL1PD7547"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL1PD5124",
      "DL51GD2268",
      "DL1PD5907",
      "DL1PD4306",
      "DL1PD6025",
      "DL51GD4210",
      "DL1PD5157",
      "DL51EV2662",
      "DL1PD5771",
      "DL1PD5886",
      "DL51GD9678",
      "DL1PD6943",
      "DL1PD8319",
      "DL1PD5644",
      "DL1PD5995"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL1PD5833",
      "DL51EV3781",
      "DL1PD5621",
      "DL51GD9033",
      "DL1PD4984",
      "DL1PD8421",
      "DL1PD5938",
      "DL51GD9063",
      "DL1PD8392",
      "DL1PD8784",
      "DL1PD8922",
      "DL51GD9084",
      "DL1PD5985",
      "DL51GD3300",
      "DL51EV2544"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL1PD5838",
      "DL51GD9081",
      "DL1PD5755",
      "DL51GD2224",
      "DL1PD8226",
      "DL1PD5452",
      "DL1PD4565",
      "DL1PD5446",
      "DL1PD9950",
      "DL1PD6110",
      "DL1PD5499",
      "DL1PD4248",
      "DL1PD8287",
      "DL1PD5997",
      "DL1PD4489"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL1PD8273",
      "DL51GD2554",
      "DL1PD5138",
      "DL51EV0674",
      "DL1PD8905",
      "DL51GD2228",
      "DL1PD8956",
      "DL1PD8817",
      "DL1PD4578",
      "DL51GD9044",
      "DL1PD4251",
      "DL51GD9092",
      "DL1PD4612",
      "DL1PD6116",
      "DL1PD9403"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL1PD6015",
      "DL1PD6125",
      "DL1PE0595",
      "DL1PD5514",
      "DL1PD8333",
      "DL1PD8281",
      "DL51EV3719",
      "DL1PD8455",
      "DL1PD7811",
      "DL1PD9889",
      "DL51EV3790",
      "DL1PD5291",
      "DL51GD9097",
      "DL1PD6053",
      "DL51EV9659"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL1PD5614",
      "DL1PD9962",
      "DL1PE0579",
      "DL1PD8331",
      "DL51GD2694",
      "DL51EV0438",
      "DL1PD4950",
      "DL51GD8948",
      "DL1PD5806",
      "DL1PD5025",
      "DL1PD8835",
      "DL1PD4733",
      "DL51EV3013",
      "DL1PD6378",
      "DL51GD8681"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL1PD8831",
      "DL51EV1536",
      "DL1PD7354",
      "DL1PD8425",
      "DL51GD8597",
      "DL1PD5943",
      "DL51GD1947",
      "DL51EV1722",
      "DL51GD9206",
      "DL1PD8227",
      "DL51EV0969",
      "DL1PE0182",
      "DL1PD6028",
      "DL51EV3524",
      "DL1PE0564"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL1PD4603",
      "DL1PD6442",
      "DL51EV0829",
      "DL1PD8252",
      "DL51EV3751",
      "DL1PD5892",
      "DL1PD5698",
      "DL51GD9565",
      "DL1PD6113",
      "DL51GD8969",
      "DL1PD4687",
      "DL1PD8967",
      "DL1PD7563",
      "DL1PE0530",
      "DL51EV4080"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL1PD5801",
      "DL1PD6428",
      "DL1PD8466",
      "DL51GD2731",
      "DL1PD4674",
      "DL1PD5668",
      "DL1PD5314",
      "DL51EV0895",
      "DL1PD8893",
      "DL1PD9924",
      "DL1PD6877",
      "DL51GD9161",
      "DL1PD5149",
      "DL51EV3733",
      "DL51GD2249"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL1PD5595",
      "DL1PD8134",
      "DL1PD8230",
      "DL1PD5263",
      "DL51GD9003",
      "DL1PD5896",
      "DL1PD5183",
      "DL1PD5236",
      "DL1PD5975",
      "DL1PD6790",
      "DL1PD5406",
      "DL1PD5670",
      "DL1PD8405",
      "DL1PD5231",
      "DL51EV9765"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL1PD8280",
      "DL51EV8697",
      "DL51GD8768",
      "DL51EV3193",
      "DL1PD7971",
      "DL51GD2289",
      "DL1PD5302",
      "DL1PD4602",
      "DL1PD5837",
      "DL51EV0231",
      "DL1PD4788",
      "DL1PD8839",
      "DL51EV2633",
      "DL1PD4369",
      "DL1PD6065"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL1PD4760",
      "DL51GD4281",
      "DL1PD5272",
      "DL51GD3397",
      "DL1PD6470",
      "DL1PD9967",
      "DL1PD6135",
      "DL1PD5573",
      "DL1PD5757",
      "DL1PD5932",
      "DL51EV3883",
      "DL1PD6117",
      "DL1PD8360",
      "DL1PD5686",
      "DL1PD6068"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL1PD8885",
      "DL1PD4968",
      "DL1PD4747",
      "DL1PD8632",
      "DL1PD5204",
      "DL51EV3144",
      "DL1PD4878",
      "DL1PD6030",
      "DL1PD6758",
      "DL51GD3348",
      "DL1PD8212",
      "DL51EV3572",
      "DL1PD5640",
      "DL1PD8209",
      "DL51EV3549"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL1PD7622",
      "DL51GD2527",
      "DL1PD8892",
      "DL1PD7361",
      "DL1PD5325",
      "DL51GD9519",
      "DL1PD5389",
      "DL1PE0242",
      "DL51EV0298",
      "DL1PD7534",
      "DL1PD5278",
      "DL1PE0440",
      "DL1PD9638",
      "DL1PD7915",
      "DL1PD6043"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL1PD4712",
      "DL51EV0897",
      "DL51GD8686",
      "DL51EV3708",
      "DL1PD4330",
      "DL1PD4919",
      "DL51GD9284",
      "DL1PD8016",
      "DL51GD2959",
      "DL51EV9948",
      "DL1PE0346",
      "DL51GD2910",
      "DL51GD2789",
      "DL1PD8290",
      "DL1PD5132"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL1PD9847",
      "DL51GD3991",
      "DL1PD9898",
      "DL1PD8853",
      "DL51GD9610",
      "DL1PD6157",
      "DL51EV0212",
      "DL51EV2583",
      "DL1PD5588",
      "DL1PD4816",
      "DL1PD8863",
      "DL1PD5432",
      "DL1PD5129",
      "DL51GD8525",
      "DL51EV3198"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL1PE0556",
      "DL1PD4882",
      "DL1PD6063",
      "DL1PD8288",
      "DL1PD6034",
      "DL1PD8361",
      "DL1PD6071",
      "DL1PD8910",
      "DL1PD8182",
      "DL51GD8719",
      "DL1PD8233",
      "DL1PD4716",
      "DL1PD9666",
      "DL1PD8322",
      "DL51EV3537"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL1PD6067",
      "DL1PD4697",
      "DL1PD8234",
      "DL1PD4706",
      "DL51GD3780",
      "DL51GD9757",
      "DL1PD6129",
      "DL1PD5151",
      "DL1PD5814",
      "DL1PD4639",
      "DL1PD4256",
      "DL51GD8936",
      "DL1PD8567",
      "DL1PD4581",
      "DL51GD3188"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL1PD6199",
      "DL1PD4855",
      "DL1PD5596",
      "DL1PD6358",
      "DL1PD4648",
      "DL51GD9029",
      "DL1PD5162",
      "DL1PD4940",
      "DL1PD6128",
      "DL51EV3145",
      "DL51GD9059",
      "DL1PD5415",
      "DL1PD5496",
      "DL1PD5330",
      "DL1PD7338"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL1PD8253",
      "DL1PD7906",
      "DL1PE0566",
      "DL1PD6219",
      "DL51EV3690",
      "DL1PD8326",
      "DL1PD5381",
      "DL1PD5909",
      "DL51EV9947",
      "DL1PD6050",
      "DL51EV3940",
      "DL51EV0863",
      "DL1PD6452",
      "DL51EV3529",
      "DL51GD2971"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL1PD8737",
      "DL51EV3590",
      "DL51GD3349",
      "DL1PD7558",
      "DL1PD5882",
      "DL1PD6014",
      "DL1PD7574",
      "DL51GD9009",
      "DL1PD7545",
      "DL51GD8972",
      "DL1PD4272",
      "DL51GD3226",
      "DL51EV3107",
      "DL51GD9799",
      "DL1PD5066"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL1PD9983",
      "DL1PD9954",
      "DL51GD8903",
      "DL1PD5154",
      "DL51GD8417",
      "DL1PD6270",
      "DL51GD3170",
      "DL1PD5140",
      "DL51EV0491",
      "DL1PD6136",
      "DL1PD5338",
      "DL1PD8535",
      "DL1PD4355",
      "DL1PD4346",
      "DL51EV0447"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL1PD8257",
      "DL1PD5160",
      "DL51GD2345",
      "DL1PD5942",
      "DL1PD5247",
      "DL51GD9068",
      "DL1PD8217",
      "DL1PD4847",
      "DL1PD9486",
      "DL1PD5836",
      "DL1PD7586",
      "DL1PD4839",
      "DL51EV3034",
      "DL1PD8443",
      "DL1PD7538"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL51GD2642",
      "DL1PD6395",
      "DL51EV3519",
      "DL1PD9656",
      "DL1PD8359",
      "DL1PD9528",
      "DL1PD4284",
      "DL1PD6137",
      "DL1PD8351",
      "DL1PD6708",
      "DL1PD8094",
      "DL1PD8267",
      "DL1PD5349",
      "DL51GD9094",
      "DL1PD6127"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL1PD4194",
      "DL1PD5323",
      "DL1PD8286",
      "DL1PD5190",
      "DL51GD8911",
      "DL1PD6154",
      "DL1PD4608",
      "DL51EV2043",
      "DL1PD6002",
      "DL51GD4372",
      "DL1PD6076",
      "DL51EV3562",
      "DL51EV1554",
      "DL1PD9986",
      "DL1PE0524"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL1PD6134",
      "DL51EV9875",
      "DL51EV3776",
      "DL1PD5461",
      "DL1PD4561",
      "DL1PD5462",
      "DL51GD9074",
      "DL1PD8236",
      "DL1PD8445",
      "DL1PD5418",
      "DL1PD8240",
      "DL51EV0520",
      "DL1PD7557",
      "DL1PD8213",
      "DL1PD5012"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL1PD5712",
      "DL1PD5470",
      "DL1PD8890",
      "DL51EV0203",
      "DL1PD4776",
      "DL51GD2551",
      "DL1PD4128",
      "DL1PD5649",
      "DL1PD8661",
      "DL51EV3516",
      "DL1PD8304",
      "DL51EV3062",
      "DL51GD2238",
      "DL1PD7448",
      "DL51GD2991"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL51GD9075",
      "DL1PD6101",
      "DL51GD8993",
      "DL1PD6377",
      "DL51EV0154",
      "DL1PD5135",
      "DL51GD2979",
      "DL51GD9696",
      "DL51EV3185",
      "DL1PD6107",
      "DL1PD6037",
      "DL51EV3245",
      "DL1PD5597",
      "DL1PD7290",
      "DL1PD4227"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL1PD5474",
      "DL1PD5858",
      "DL1PD8603",
      "DL51GD2521",
      "DL1PD5428",
      "DL1PD5153",
      "DL1PE0281",
      "DL51GD3798",
      "DL1PD9539",
      "DL1PD5810",
      "DL1PD5948",
      "DL1PD4594",
      "DL1PD4221",
      "DL51GD8784",
      "DL1PD4347"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL1PD5264",
      "DL1PD5445",
      "DL1PD6108",
      "DL51GD2240",
      "DL1PD4463",
      "DL1PD5281",
      "DL51GD8994",
      "DL1PD4638",
      "DL1PD8193",
      "DL1PD4124",
      "DL1PD4872",
      "DL1PD8295",
      "DL1PD4591",
      "DL1PD4304",
      "DL51GD9062"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL1PD9560",
      "DL1PD5711",
      "DL1PD4558",
      "DL51GD2038",
      "DL1PD4800",
      "DL51GD9672",
      "DL1PD4366",
      "DL1PD4483",
      "DL51GD8998",
      "DL51EV2554",
      "DL1PD5872",
      "DL51GD9077",
      "DL51EV3878",
      "DL1PD8581",
      "DL1PD5137"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL51GD8924",
      "DL1PD5186",
      "DL51EV9715",
      "DL51EV3046",
      "DL1PD8413",
      "DL1PD4793",
      "DL1PD6006",
      "DL51GD9596",
      "DL1PD5347",
      "DL51EV0884",
      "DL1PD4749",
      "DL1PD5908",
      "DL51GD8922",
      "DL51GD9007",
      "DL51EV3574"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL51GD9031",
      "DL1PD6801",
      "DL51GD8498",
      "DL51GD2279",
      "DL1PD5819",
      "DL51GD2385",
      "DL51GD8917",
      "DL51EV9771",
      "DL1PD8760",
      "DL51EV9718",
      "DL51GD9053",
      "DL51EV0408",
      "DL1PD7958",
      "DL1PD8815",
      "DL1PD4197"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL51EV3161",
      "DL1PD5894",
      "DL51EV1704",
      "DL1PD7526",
      "DL1PD8300",
      "DL1PD4344",
      "DL1PD4554",
      "DL1PD8219",
      "DL1PD5083",
      "DL51EV9796",
      "DL1PD8231",
      "DL1PD4206",
      "DL1PD8353",
      "DL51GD8747",
      "DL1PD6038"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL1PD5485",
      "DL1PD6069",
      "DL51GD9042",
      "DL1PD4811",
      "DL51EV1729",
      "DL1PD7199",
      "DL1PE0306",
      "DL51EV0143",
      "DL51EV3041",
      "DL1PD5036",
      "DL1PD4129",
      "DL51EV3766",
      "DL51GD2966",
      "DL1PD8464",
      "DL1PD8775"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL51GD9726",
      "DL1PD7617",
      "DL51GD9014",
      "DL51EV3922",
      "DL51GD9096",
      "DL1PD5337",
      "DL1PD8184",
      "DL1PD8063",
      "DL1PD8369",
      "DL51GD9013",
      "DL1PD5336",
      "DL51GD8521",
      "DL1PD5395",
      "DL1PD6126",
      "DL51GD9056"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL51GD8584",
      "DL1PD8563",
      "DL51GD2931",
      "DL1PD6079",
      "DL51EV3170",
      "DL1PD5178",
      "DL1PD8145",
      "DL51EV1778",
      "DL1PD4742",
      "DL51EV3209",
      "DL1PD4600",
      "DL1PD6269",
      "DL1PE0366",
      "DL1PE0349",
      "DL1PD5488"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL51EV3770",
      "DL1PD4913",
      "DL1PD8250",
      "DL1PD7514",
      "DL1PD4630",
      "DL1PD7594",
      "DL51EV3950",
      "DL1PD5165",
      "DL1PD5005",
      "DL1PD5607",
      "DL1PD8585",
      "DL51EV3039",
      "DL1PD5056",
      "DL1PD5634",
      "DL1PD5376"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL1PD4522",
      "DL1PD4485",
      "DL1PD6041",
      "DL1PD5282",
      "DL1PD7946",
      "DL1PD5910",
      "DL51EV3569",
      "DL1PD6089",
      "DL1PD5211",
      "DL1PD9073",
      "DL51GD2277",
      "DL1PD5654",
      "DL51GD8963",
      "DL51GD2610",
      "DL1PD4577"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL1PD7562",
      "DL51EV3358",
      "DL1PD4705",
      "DL1PD9730",
      "DL1PD4685",
      "DL1PD5895",
      "DL1PD9840",
      "DL1PD6160",
      "DL51GD3500",
      "DL1PD5842",
      "DL1PD5831",
      "DL51EV9709",
      "DL1PD5575",
      "DL1PD5912",
      "DL1PD6008"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL1PD5883",
      "DL1PD5973",
      "DL1PD5930",
      "DL51GD3132",
      "DL1PD6368",
      "DL1PD8293",
      "DL51GD8995",
      "DL1PD8208",
      "DL1PD5143",
      "DL1PD4891",
      "DL51GD3775",
      "DL1PD5676",
      "DL1PD6042",
      "DL1PD6088",
      "DL51GD8721"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL1PD5811",
      "DL51GD2358",
      "DL1PD5150",
      "DL1PD6144",
      "DL1PD4926",
      "DL1PD5940",
      "DL1PD4317",
      "DL51EV3554",
      "DL1PD6005",
      "DL1PD5944",
      "DL1PD5923",
      "DL1PD6123",
      "DL1PD5888",
      "DL1PD5493",
      "DL51GD2342"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL1PD5450",
      "DL1PD5952",
      "DL1PD5581",
      "DL1PD5643",
      "DL1PD5974",
      "DL1PD5924",
      "DL51GD2638",
      "DL1PD5893",
      "DL1PD5118",
      "DL1PD5881",
      "DL1PD5635",
      "DL1PD5753",
      "DL1PD5916",
      "DL1PD5696",
      "DL1PD5176"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL1PD7034",
      "DL1PD5584",
      "DL1PD6004",
      "DL1PD6393",
      "DL1PD5189",
      "DL51GD2310",
      "DL51GD2857",
      "DL1PD5764",
      "DL1PD6180",
      "DL1PD4085",
      "DL51GD3122",
      "DL51GD2876",
      "DL51GD2616",
      "DL51EV1725",
      "DL1PD8380"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL51EV3191",
      "DL1PE0146",
      "DL51GD2016",
      "DL1PD8703",
      "DL1PD8978",
      "DL51GD3739",
      "DL1PD5667",
      "DL51EV9703",
      "DL51EV3092",
      "DL51EV3745",
      "DL1PD5751",
      "DL1PD5234",
      "DL1PD4358",
      "DL1PD5914",
      "DL1PD8315"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL51GD2293",
      "DL1PD5098",
      "DL1PD4588",
      "DL1PD6422",
      "DL1PD4723",
      "DL51GD2254",
      "DL1PD8376",
      "DL1PD4604",
      "DL1PD5947",
      "DL51EV3377",
      "DL1PD5922",
      "DL1PE0291",
      "DL1PD5101",
      "DL51GD8600",
      "DL1PD8363"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL1PD4598",
      "DL1PD5391",
      "DL51EV3123",
      "DL1PD4650",
      "DL51EV3788",
      "DL1PD8362",
      "DL1PD7945",
      "DL1PD7953",
      "DL51EV3747",
      "DL1PD7942",
      "DL1PD7502",
      "DL1PD5355",
      "DL1PD4610",
      "DL1PD9958",
      "DL1PD7976"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL1PD8459",
      "DL1PD8625",
      "DL51GD2984",
      "DL1PD5653",
      "DL51GD2363",
      "DL51GD2315",
      "DL51EV3701",
      "DL1PD4665",
      "DL1PD9466",
      "DL51GD8543",
      "DL1PD5142",
      "DL1PD4673",
      "DL1PD8367",
      "DL1PD8255",
      "DL1PD5256"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL51EV2552",
      "DL1PD5386",
      "DL51GD8532",
      "DL1PD4266",
      "DL1PD8800",
      "DL1PD5945",
      "DL1PD8197",
      "DL51GD2123",
      "DL51GD9021",
      "DL1PD7713",
      "DL1PE0185",
      "DL51GD8514",
      "DL1PD5067",
      "DL51EV0451",
      "DL51EV3737"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL51EV2636",
      "DL51GD9250",
      "DL51EV3158",
      "DL1PD4989",
      "DL1PD4516",
      "DL51GD8909",
      "DL1PD9982",
      "DL51EV3175",
      "DL1PE0176",
      "DL1PD8266",
      "DL1PD5172",
      "DL51GD3737",
      "DL1PD8355",
      "DL51GD2757",
      "DL1PD9957"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL51GD2229",
      "DL51GD2282",
      "DL1PD5949",
      "DL51GD9079",
      "DL1PD7499",
      "DL51GD2623",
      "DL1PD8179",
      "DL51EV9770",
      "DL1PD5950",
      "DL1PD4321",
      "DL1PD4273",
      "DL51EV3343",
      "DL1PD7910",
      "DL1PD4622",
      "DL1PD8175"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL1PD4659",
      "DL1PD8472",
      "DL1PD4186",
      "DL1PD4964",
      "DL1PD8343",
      "DL1PD7956",
      "DL51EV3141",
      "DL51GD8789",
      "DL1PE0147",
      "DL1PD8204",
      "DL51GD8576",
      "DL1PE0154",
      "DL51GD3105",
      "DL1PD8670",
      "DL51GD9088"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL1PD7595",
      "DL51EV9074",
      "DL1PD8202",
      "DL51EV3834",
      "DL1PD8303",
      "DL51GD2327",
      "DL1PD6061",
      "DL1PD8906",
      "DL1PD8944",
      "DL51GD8622",
      "DL1PD5313",
      "DL51GD3142",
      "DL1PD8190",
      "DL51GD2526",
      "DL1PD8756"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL51EV0411",
      "DL1PD8720",
      "DL1PD4131",
      "DL1PD4277",
      "DL1PD7966",
      "DL1PD8820",
      "DL51GD8692",
      "DL51EV0123",
      "DL1PD5357",
      "DL1PD4245",
      "DL51EV3851",
      "DL51EV3280",
      "DL51EV3533",
      "DL1PD4859",
      "DL1PD7881"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL1PD5845",
      "DL1PD9882",
      "DL1PD8244",
      "DL1PD8590",
      "DL51GD2611",
      "DL1PD8743",
      "DL1PD5041",
      "DL1PD5951",
      "DL51EV1737",
      "DL51EV1496",
      "DL1PD4315",
      "DL51GD2862",
      "DL1PD4429",
      "DL1PD8215",
      "DL1PD5780"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL1PD7337",
      "DL51EV3285",
      "DL51GD8919",
      "DL1PD8426",
      "DL51GD2285",
      "DL51GD9093",
      "DL1PD6178",
      "DL1PD5133",
      "DL1PD9186",
      "DL1PD4992",
      "DL1PD8358",
      "DL1PD5682",
      "DL51EV1871",
      "DL1PD4377",
      "DL1PD5245"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL51EV9607",
      "DL51GD3303",
      "DL1PD5276",
      "DL1PD9672",
      "DL51GD2207",
      "DL51GD8549",
      "DL1PD5340",
      "DL1PD7975",
      "DL1PD9678",
      "DL51EV3118",
      "DL51GD8467",
      "DL1PD8069",
      "DL1PD8675",
      "DL51GD2260",
      "DL1PD5960"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL51EV2821",
      "DL51EV3263",
      "DL1PD8889",
      "DL51GD8566",
      "DL1PD6020",
      "DL1PD8348",
      "DL51GD2690",
      "DL51GD8942",
      "DL1PD9535",
      "DL51GD9554",
      "DL1PD5853",
      "DL51GD9663",
      "DL1PD5339",
      "DL1PD8432",
      "DL51GD8606"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL51GD9040",
      "DL51EV0403",
      "DL1PD4993",
      "DL1PD4982",
      "DL1PD5203",
      "DL51GD2737",
      "DL51GD3186",
      "DL1PD5458",
      "DL1PD5648",
      "DL1PD5287",
      "DL1PD7556",
      "DL51EV3125",
      "DL51GD2533",
      "DL51GD2890",
      "DL51EV9931"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL1PD4331",
      "DL51GD2568",
      "DL51GD2851",
      "DL1PD9040",
      "DL51GD2148",
      "DL1PD4679",
      "DL1PD4948",
      "DL1PD4102",
      "DL51GD2068",
      "DL1PD7486",
      "DL51EV0821",
      "DL1PD8279",
      "DL51EV1764",
      "DL1PD5226",
      "DL51EV3789"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL1PD7923",
      "DL1PD6835",
      "DL51EV1882",
      "DL1PD9005",
      "DL1PD4973",
      "DL51GD2613",
      "DL1PD5935",
      "DL1PD5342",
      "DL51EV8675",
      "DL1PD7456",
      "DL1PD5695",
      "DL1PD9384",
      "DL51EV9725",
      "DL51EV1557",
      "DL1PD7484"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL51EV3282",
      "DL1PD5232",
      "DL51GD2520",
      "DL1PD8357",
      "DL51EV1660",
      "DL51GD3345",
      "DL1PD8479",
      "DL1PD5904",
      "DL1PD7491",
      "DL1PD5941",
      "DL1PD5558",
      "DL1PD8218",
      "DL51GD2223",
      "DL1PD5962",
      "DL1PD5752"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL1PD5583",
      "DL51GD2550",
      "DL1PD5372",
      "DL51GD2942",
      "DL1PD9951",
      "DL1PD5171",
      "DL1PD7650",
      "DL1PD5905",
      "DL1PD8258",
      "DL1PD5110",
      "DL1PD6047",
      "DL1PD5906",
      "DL1PD7870",
      "DL51GD1496",
      "DL1PD8235"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL1PD6864",
      "DL1PD9949",
      "DL1PD7564",
      "DL1PD8379",
      "DL1PD4576",
      "DL1PD8833",
      "DL1PD7498",
      "DL1PD4520",
      "DL1PD6003",
      "DL51GD3372",
      "DL1PD8021",
      "DL51GD2631",
      "DL1PD6035",
      "DL1PD6059",
      "DL1PD7544"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL1PD7578",
      "DL1PD5978",
      "DL1PD5014",
      "DL1PD5638",
      "DL1PD5776",
      "DL1PD5145",
      "DL1PD5212",
      "DL51GD2906",
      "DL1PD5913",
      "DL1PD5933",
      "DL1PD5732",
      "DL1PD7554",
      "DL51GD9054",
      "DL1PD5030",
      "DL1PD5305"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL1PD5242",
      "DL1PD8386",
      "DL51EV1069",
      "DL51GD8760",
      "DL1PD6766",
      "DL51EV0861",
      "DL51GD8599",
      "DL51EV9773",
      "DL51EV0957",
      "DL51GD8908",
      "DL51EV1061",
      "DL1PD6752",
      "DL51GD8676",
      "DL51EV0946",
      "DL51GD8413"
    ]
  },
  {
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL1PD6680",
      "DL51GD3208",
      "DL1PD5991",
      "DL1PD9455"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL1PD4960",
      "DL1PD4844",
      "DL1PD5190",
      "DL1PD9514",
      "DL1PD5727",
      "DL51GD2303",
      "DL51GD2315",
      "DL1PD5699",
      "DL51GD2321",
      "DL51GD9576",
      "DL1PD4697",
      "DL1PD5761",
      "DL51GD9659",
      "DL51EV3940",
      "DL1PD4832"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL51GD4100",
      "DL1PD6060",
      "DL1PD4769",
      "DL51GD9678",
      "DL1PD5984",
      "DL1PD8973",
      "DL1PD9840",
      "DL51GD9060",
      "DL1PD8947",
      "DL51GD9063",
      "DL1PD5485",
      "DL1PD8734",
      "DL1PD5992",
      "DL51GD9099",
      "DL1PD8310"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL1PD8209",
      "DL1PD8267",
      "DL1PD5734",
      "DL1PD5948",
      "DL1PD5713",
      "DL51EV1730",
      "DL1PD5515",
      "DL51GD9007",
      "DL1PD5639",
      "DL1PD8344",
      "DL51GD9055",
      "DL1PD5681",
      "DL51EV3573",
      "DL51GD9049",
      "DL1PD4867"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL1PD5221",
      "DL1PD8903",
      "DL1PD4188",
      "DL1PD4986",
      "DL51GD3221",
      "DL1PD8463",
      "DL1PD6016",
      "DL51GD9047",
      "DL51EV3117",
      "DL51GD9012",
      "DL51GD9799",
      "DL1PD5431",
      "DL1PD5621",
      "DL51EV9926",
      "DL51GD2653"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL1PD5705",
      "DL1PD5553",
      "DL1PD5437",
      "DL1PD6044",
      "DL1PD4306",
      "DL1PD5372",
      "DL1PD4878",
      "DL1PD8784",
      "DL1PD4984",
      "DL1PD4856",
      "DL51GD8935",
      "DL1PD8324",
      "DL1PE0141",
      "DL1PD5704",
      "DL51EV3377"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL51EV9987",
      "DL1PD5514",
      "DL51EV3118",
      "DL51EV3793",
      "DL51EV2505",
      "DL1PD5886",
      "DL51GD2979",
      "DL51GD2546",
      "DL1PD5763",
      "DL51EV0897",
      "DL1PD5025",
      "DL51GD2518",
      "DL1PD5995",
      "DL1PD8740",
      "DL1PD5771"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL1PD4664",
      "DL1PD6943",
      "DL51GD2689",
      "DL1PD5746",
      "DL1PD5468",
      "DL1PD8288",
      "DL1PD6019",
      "DL51GD9094",
      "DL1PD5907",
      "DL51GD9084",
      "DL1PD5833",
      "DL1PD8334",
      "DL51GD9079",
      "DL1PD8210",
      "DL1PD4365"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL1PD5126",
      "DL1PD5022",
      "DL1PD8319",
      "DL51GD3132",
      "DL1PD5452",
      "DL51GD9021",
      "DL1PD5892",
      "DL51GD9161",
      "DL51EV3746",
      "DL1PD5644",
      "DL1PD8855",
      "DL1PD5446",
      "DL1PD5985",
      "DL1PD8425",
      "DL51GD9081"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL51GD4210",
      "DL1PD5499",
      "DL51GD2285",
      "DL1PD5831",
      "DL1PD5997",
      "DL1PD9904",
      "DL1PD5904",
      "DL1PD5112",
      "DL1PD5938",
      "DL1PD5698",
      "DL1PD4251",
      "DL1PD5755",
      "DL1PD4788",
      "DL1PD6053",
      "DL51EV0895"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL1PD6046",
      "DL1PD8226",
      "DL51GD2258",
      "DL1PD8455",
      "DL1PD5868",
      "DL51EV3560",
      "DL1PD6025",
      "DL1PD9958",
      "DL1PD8849",
      "DL51GD8576",
      "DL1PD4733",
      "DL51GD8974",
      "DL51GD9092",
      "DL1PD8817",
      "DL51GD2239"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL1PD8333",
      "DL1PD5614",
      "DL51EV3154",
      "DL51GD9610",
      "DL1PD7811",
      "DL1PE0506",
      "DL1PD4612",
      "DL1PD8351",
      "DL51EV3551",
      "DL1PD8831",
      "DL1PD8331",
      "DL51EV3014",
      "DL51GD2694",
      "DL1PD4950",
      "DL1PD5088"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL1PD7354",
      "DL1PD4248",
      "DL1PD5748",
      "DL1PD8363",
      "DL1PD6442",
      "DL51GD9003",
      "DL1PD5838",
      "DL1PD8922",
      "DL51EV0438",
      "DL1PD4510",
      "DL1PD7538",
      "DL1PD8369",
      "DL1PD5302",
      "DL51GD8972",
      "DL1PD5640"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL1PE0188",
      "DL1PD6125",
      "DL1PD4603",
      "DL51GD9529",
      "DL1PE0145",
      "DL51EV0851",
      "DL1PD5686",
      "DL51EV8685",
      "DL51GD2984",
      "DL1PD5183",
      "DL1PD8228",
      "DL1PD5386",
      "DL51GD8969",
      "DL51EV2585",
      "DL1PD5604"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL51GD3996",
      "DL1PD5588",
      "DL1PD5874",
      "DL1PD4283",
      "DL51GD9218",
      "DL1PD5231",
      "DL51GD9565",
      "DL1PD5638",
      "DL1PD9974",
      "DL1PD5314",
      "DL51GD9040",
      "DL1PD6042",
      "DL1PD5943",
      "DL1PD4687",
      "DL51GD8525"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL1PD5263",
      "DL51EV3708",
      "DL1PD8207",
      "DL51EV8687",
      "DL1PD5129",
      "DL51GD2289",
      "DL1PD8466",
      "DL1PD9880",
      "DL1PD5896",
      "DL1PD5573",
      "DL1PD8927",
      "DL1PD7361",
      "DL1PD8589",
      "DL1PD6123",
      "DL1PD5272"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL1PD6065",
      "DL1PD5406",
      "DL51GD9596",
      "DL1PD6378",
      "DL1PD4760",
      "DL51GD8784",
      "DL1PD8284",
      "DL51GD2554",
      "DL1PD5236",
      "DL51GD2631",
      "DL1PD4793",
      "DL51EV0451",
      "DL1PD6028",
      "DL1PD8360",
      "DL1PD5204"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL1PD4369",
      "DL1PD5880",
      "DL1PD8783",
      "DL1PD8437",
      "DL1PD6043",
      "DL1PD6853",
      "DL1PD4968",
      "DL1PD6428",
      "DL51GD2731",
      "DL1PD5975",
      "DL1PD4674",
      "DL51EV3143",
      "DL1PD5066",
      "DL51EV3850",
      "DL1PD5932"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL1PD5711",
      "DL1PD6129",
      "DL1PD8839",
      "DL51GD3348",
      "DL1PD4352",
      "DL1PD6117",
      "DL1PD7482",
      "DL1PD5595",
      "DL51EV3175",
      "DL51GD9663",
      "DL1PD7622",
      "DL1PD5322",
      "DL51EV1622",
      "DL1PD4321",
      "DL1PD6030"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL1PD6395",
      "DL1PD9432",
      "DL1PD5389",
      "DL1PD7906",
      "DL51GD8686",
      "DL1PD7990",
      "DL1PD4716",
      "DL51EV3766",
      "DL51EV9770",
      "DL1PD9929",
      "DL1PD8258",
      "DL1PD6219",
      "DL51EV0884",
      "DL1PD6157",
      "DL1PD8337"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL1PD6051",
      "DL1PD8036",
      "DL51GD9284",
      "DL51GD2148",
      "DL1PD8287",
      "DL51EV0231",
      "DL1PD4882",
      "DL51EV9993",
      "DL51GD9757",
      "DL1PD4672",
      "DL1PD8563",
      "DL1PD4855",
      "DL1PD8290",
      "DL51GD8963",
      "DL1PD6116"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL51GD8680",
      "DL1PD5432",
      "DL1PD4453",
      "DL51GD8911",
      "DL1PD6063",
      "DL1PD8218",
      "DL51GD4074",
      "DL51EV3878",
      "DL51GD2255",
      "DL1PD5151",
      "DL51EV3136",
      "DL51GD3318",
      "DL51EV2076",
      "DL1PD9882",
      "DL1PD5781"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL1PD8364",
      "DL1PE0132",
      "DL1PD4816",
      "DL1PD8271",
      "DL1PD5132",
      "DL1PD5909",
      "DL1PD6358",
      "DL1PD8842",
      "DL1PD5536",
      "DL51GD2280",
      "DL1PD6452",
      "DL51GD3349",
      "DL1PD9546",
      "DL1PD8889",
      "DL1PD5140"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL1PD5792",
      "DL1PD8431",
      "DL1PD6071",
      "DL51EV9768",
      "DL1PD6050",
      "DL1PD5325",
      "DL1PD8367",
      "DL1PD9962",
      "DL1PD4267",
      "DL51GD2966",
      "DL1PD4706",
      "DL1PD9058",
      "DL1PD8269",
      "DL1PD7578",
      "DL1PD7545"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL1PD6128",
      "DL51GD3347",
      "DL1PD6049",
      "DL1PD8552",
      "DL1PD5979",
      "DL1PD5682",
      "DL51GD9672",
      "DL51EV3145",
      "DL1PD4284",
      "DL1PD6069",
      "DL1PD9566",
      "DL51GD9044",
      "DL1PD6017",
      "DL1PD8562",
      "DL1PD5496"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL51EV1747",
      "DL1PD8222",
      "DL51GD9685",
      "DL1PD5418",
      "DL51GD2971",
      "DL1PD5942",
      "DL51GD8998",
      "DL1PD8379",
      "DL1PD4194",
      "DL1PD5597",
      "DL51GD8993",
      "DL51GD8417",
      "DL1PD5381",
      "DL51GD9013",
      "DL51GD2521"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL1PD4186",
      "DL1PD8212",
      "DL51EV3570",
      "DL51GD8919",
      "DL1PD5712",
      "DL1PD5696",
      "DL1PD8522",
      "DL1PD6708",
      "DL1PD4355",
      "DL1PD4368",
      "DL1PD4839",
      "DL51GD9089",
      "DL1PD4602",
      "DL1PD5154",
      "DL1PD8318"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL1PD8362",
      "DL1PD9943",
      "DL51GD9029",
      "DL1PD8359",
      "DL1PD6067",
      "DL1PD5783",
      "DL1PD4272",
      "DL51EV0298",
      "DL1PD5882",
      "DL51GD3136",
      "DL1PD5338",
      "DL1PD4989",
      "DL1PD6137",
      "DL51GD2235",
      "DL1PD4847"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL51GD8995",
      "DL1PD6134",
      "DL1PD8297",
      "DL1PD7542",
      "DL1PD5323",
      "DL51EV2633",
      "DL1PD5596",
      "DL1PD5349",
      "DL51EV8634",
      "DL1PD8826",
      "DL51GD8994",
      "DL1PD6003",
      "DL51EV3115",
      "DL1PD4648",
      "DL51GD9057"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL1PD8723",
      "DL1PD8353",
      "DL1PD9486",
      "DL1PD8327",
      "DL51GD9096",
      "DL1PD5186",
      "DL1PD9562",
      "DL1PD4776",
      "DL51GD9554",
      "DL1PD4256",
      "DL1PD4190",
      "DL1PD6101",
      "DL1PD4803",
      "DL1PD5076",
      "DL1PD5649"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL1PD8459",
      "DL1PD5461",
      "DL1PD5135",
      "DL1PD8638",
      "DL1PD6154",
      "DL1PD8342",
      "DL1PD4919",
      "DL1PD5336",
      "DL51GD3747",
      "DL1PD8273",
      "DL1PD6037",
      "DL1PD8328",
      "DL51GD2991",
      "DL51EV0520",
      "DL51GD3170"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL1PD5247",
      "DL1PD5098",
      "DL1PD4561",
      "DL1PD6021",
      "DL1PD8030",
      "DL51EV0143",
      "DL1PD4608",
      "DL1PD9907",
      "DL1PD5908",
      "DL1PD6377",
      "DL51EV3185",
      "DL1PD4591",
      "DL51GD9017",
      "DL1PD8361",
      "DL51GD9074"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL1PD4315",
      "DL1PD5470",
      "DL1PD5462",
      "DL1PD6068",
      "DL1PD6108",
      "DL51EV0184",
      "DL1PD5906",
      "DL51GD8615",
      "DL51GD9075",
      "DL1PD8051",
      "DL51EV0816",
      "DL1PD4334",
      "DL51EV2556",
      "DL51EV3709",
      "DL51EV3062"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL1PD6422",
      "DL1PD5330",
      "DL1PD5810",
      "DL1PD9554",
      "DL51GD9042",
      "DL51EV3034",
      "DL1PD4891",
      "DL51EV3245",
      "DL1PD4676",
      "DL1PD5474",
      "DL1PD5428",
      "DL1PD4749",
      "DL1PD5445",
      "DL1PD5583",
      "DL51GD9097"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL1PD5581",
      "DL1PD6199",
      "DL51GD9025",
      "DL51EV3553",
      "DL1PD8295",
      "DL51GD2944",
      "DL51GD2562",
      "DL1PD5157",
      "DL51GD2576",
      "DL51EV0212",
      "DL1PD5695",
      "DL51GD9615",
      "DL1PD5153",
      "DL1PD5872",
      "DL1PD8315"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL1PD8413",
      "DL1PD4346",
      "DL1PD6006",
      "DL1PD5217",
      "DL1PD4842",
      "DL1PD9758",
      "DL1PD5894",
      "DL1PD9975",
      "DL1PD8479",
      "DL1PD6038",
      "DL1PD5137",
      "DL1PD4743",
      "DL51EV9772",
      "DL1PD9569",
      "DL51EV2602"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL1PD5953",
      "DL1PD5347",
      "DL51EV3384",
      "DL1PD8404",
      "DL1PD5505",
      "DL1PD4594",
      "DL1PD7476",
      "DL1PD5819",
      "DL1PD4479",
      "DL51GD8415",
      "DL1PD4375",
      "DL1PD7552",
      "DL1PD8236",
      "DL51EV3194",
      "DL51GD2249"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL51EV0491",
      "DL1PD6709",
      "DL1PD8253",
      "DL51GD9206",
      "DL51GD8768",
      "DL1PD6269",
      "DL1PD4330",
      "DL51EV4022",
      "DL1PD5643",
      "DL1PD4948",
      "DL1PD4463",
      "DL1PE0440",
      "DL1PD5340",
      "DL1PD5395",
      "DL51EV3714"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL51GD2250",
      "DL1PD6126",
      "DL1PD5278",
      "DL51GD2914",
      "DL51GD9056",
      "DL1PD4633",
      "DL1PD4811",
      "DL1PD4600",
      "DL51GD8479",
      "DL51EV3796",
      "DL51GD2016",
      "DL1PD7514",
      "DL51GD8590",
      "DL1PD6135",
      "DL1PD5014"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL51GD8903",
      "DL1PD7528",
      "DL1PD7963",
      "DL1PD7547",
      "DL1PD8535",
      "DL51GD9002",
      "DL1PD5944",
      "DL51EV3581",
      "DL1PD6089",
      "DL51GD2287",
      "DL1PD4129",
      "DL1PD5194",
      "DL51GD8532",
      "DL1PD5178",
      "DL1PD6041"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL51EV3209",
      "DL1PD9934",
      "DL51EV3552",
      "DL1PD4085",
      "DL51GD9726",
      "DL51EV9749",
      "DL51EV3166",
      "DL51GD9696",
      "DL51EV2596",
      "DL1PD5488",
      "DL1PD7955",
      "DL1PD8591",
      "DL1PD4197",
      "DL1PD4742",
      "DL1PD5354"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL1PD5910",
      "DL51EV9620",
      "DL51EV3780",
      "DL51GD8917",
      "DL1PD5287",
      "DL1PD8901",
      "DL1PD5229",
      "DL1PD4913",
      "DL1PD6004",
      "DL1PD9978",
      "DL1PD5337",
      "DL1PD6270",
      "DL1PD4489",
      "DL1PD4747",
      "DL51GD8942"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL51GD2257",
      "DL51EV1844",
      "DL1PD9523",
      "DL1PD5836",
      "DL1PD7498",
      "DL1PD5056",
      "DL1PD6008",
      "DL1PD5036",
      "DL1PD5146",
      "DL1PD8117",
      "DL1PD5889",
      "DL51GD9077",
      "DL1PD6136",
      "DL51GD8948",
      "DL1PD5861"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL1PD6724",
      "DL1PD4344",
      "DL1PD5933",
      "DL1PD6085",
      "DL1PD5083",
      "DL51GD2635",
      "DL1PD5005",
      "DL1PD7546",
      "DL51GD3226",
      "DL1PD6393",
      "DL1PD5912",
      "DL1PD5962",
      "DL51GD2389",
      "DL1PD8402",
      "DL51GD3103"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL51EV1574",
      "DL51GD3369",
      "DL51EV0154",
      "DL1PD6064",
      "DL1PD5905",
      "DL1PD6855",
      "DL1PD4128",
      "DL1PD5881",
      "DL51GD2278",
      "DL1PD4532",
      "DL1PD5934",
      "DL1PD5774",
      "DL1PD5174",
      "DL1PD6823",
      "DL1PD5171"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL1PD5375",
      "DL1PD8471",
      "DL51GD2277",
      "DL1PD5890",
      "DL1PD5728",
      "DL1PD6011",
      "DL1PD5676",
      "DL1PD8234",
      "DL51GD3500",
      "DL51GD8924",
      "DL1PD5949",
      "DL1PD5558",
      "DL1PD5242",
      "DL1PD4566",
      "DL1PD5584"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL1PD5936",
      "DL1PD5635",
      "DL1PD5952",
      "DL51EV0830",
      "DL1PD6234",
      "DL1PD5895",
      "DL51EV0829",
      "DL1PD6166",
      "DL51EV3736",
      "DL1PD5350",
      "DL1PD5264",
      "DL1PD5415",
      "DL51GD2332",
      "DL1PD5426",
      "DL51GD8795"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL1PD5118",
      "DL1PD6079",
      "DL1PD4640",
      "DL1PD5286",
      "DL1PD4926",
      "DL1PD5189",
      "DL51GD2790",
      "DL51GD2857",
      "DL51GD4079",
      "DL1PD5751",
      "DL1PD5760",
      "DL1PD8380",
      "DL1PD4302",
      "DL51GD3130",
      "DL51GD2862"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL1PD9897",
      "DL51GD2253",
      "DL51EV3191",
      "DL1PD4358",
      "DL1PD5172",
      "DL51EV0674",
      "DL1PD6002",
      "DL1PD6453",
      "DL51GD2584",
      "DL1PD5234",
      "DL51GD2737",
      "DL1PD8180",
      "DL1PD9967",
      "DL51GD2226",
      "DL1PD5667"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL1PD4576",
      "DL51EV3851",
      "DL51GD2383",
      "DL51EV3358",
      "DL51EV3747",
      "DL1PD6180",
      "DL1PD8887",
      "DL1PD5192",
      "DL1PD4604",
      "DL51GD3114",
      "DL1PD4588",
      "DL1PD8445",
      "DL1PD5914",
      "DL51GD2623",
      "DL1PD9259"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL1PD4746",
      "DL1PD5935",
      "DL51GD2876",
      "DL1PE0624",
      "DL1PD8306",
      "DL1PD7976",
      "DL1PD8729",
      "DL1PD8803",
      "DL51EV2686",
      "DL1PD8452",
      "DL51EV1779",
      "DL1PD8336",
      "DL51GD8692",
      "DL1PD5947",
      "DL1PD5211"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL51GD8521",
      "DL1PD8321",
      "DL1PD5950",
      "DL1PD4650",
      "DL1PD5355",
      "DL1PD5124",
      "DL1PD8961",
      "DL1PD8225",
      "DL1PD5293",
      "DL1PD5074",
      "DL1PD5391",
      "DL1PD5142",
      "DL1PD8323",
      "DL51GD8954",
      "DL51GD8566"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL51EV4177",
      "DL1PD5893",
      "DL1PE0152",
      "DL1PD4333",
      "DL1PD4993",
      "DL51EV3737",
      "DL1PE0172",
      "DL1PD5657",
      "DL51GD9022",
      "DL51GD3106",
      "DL1PD5120",
      "DL1PD5479",
      "DL1PE0103",
      "DL51EV3199",
      "DL1PD8465"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL51EV3016",
      "DL1PD5218",
      "DL51GD4232",
      "DL1PD5417",
      "DL1PD4245",
      "DL51GD4046",
      "DL51GD2638",
      "DL1PD5945",
      "DL1PD5930",
      "DL51EV1678",
      "DL1PD4516",
      "DL1PD5940",
      "DL1PD8247",
      "DL1PD9698",
      "DL51GD2327"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL51GD8721",
      "DL1PD4580",
      "DL1PD8208",
      "DL51EV3722",
      "DL1PD5778",
      "DL51GD2323",
      "DL1PD7656",
      "DL51GD8701",
      "DL51GD8791",
      "DL51EV0123",
      "DL1PD8283",
      "DL51EV0447",
      "DL1PD8806",
      "DL1PD8898",
      "DL51EV3555"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL1PD4659",
      "DL1PD9908",
      "DL51GD9053",
      "DL51GD2504",
      "DL1PD8919",
      "DL1PD8670",
      "DL51EV2525",
      "DL51EV3122",
      "DL1PD7923",
      "DL1PD8440",
      "DL1PD8477",
      "DL51GD2910",
      "DL51EV2581",
      "DL51EV1879",
      "DL1PD8296"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL51GD2599",
      "DL51EV3190",
      "DL51GD9088",
      "DL1PD5255",
      "DL1PD6174",
      "DL51GD2937",
      "DL1PD7501",
      "DL51GD3188",
      "DL1PD5253",
      "DL1PD5857",
      "DL1PD8204",
      "DL51EV0203",
      "DL51EV8676",
      "DL1PD4377",
      "DL1PD8128"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL1PD5884",
      "DL51EV0539",
      "DL51GD8556",
      "DL51EV3739",
      "DL1PD5280",
      "DL1PE0117",
      "DL51GD9093",
      "DL51GD9009",
      "DL1PD6178",
      "DL51GD8949",
      "DL1PD5160",
      "DL1PD4161",
      "DL1PD8737",
      "DL1PD6947",
      "DL1PD8736"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL1PD4119",
      "DL51EV3626",
      "DL51GD3743",
      "DL1PD5357",
      "DL51EV3524",
      "DL1PD5951",
      "DL1PD7918",
      "DL1PD8883",
      "DL51EV1760",
      "DL1PD8875",
      "DL1PD9903",
      "DL1PD5507",
      "DL51GD2252",
      "DL51EV3812",
      "DL1PD4274"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL1PD8443",
      "DL51EV1708",
      "DL1PD8743",
      "DL51GD2214",
      "DL1PD8650",
      "DL1PD5133",
      "DL51GD2969",
      "DL1PD9788",
      "DL51EV0408",
      "DL1PD7073",
      "DL1PD8058",
      "DL1PD5899",
      "DL1PD9584",
      "DL1PD4555",
      "DL51GD8549"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL1PD7884",
      "DL1PD6005",
      "DL51EV1869",
      "DL51GD4016",
      "DL1PD8250",
      "DL1PD8281",
      "DL1PD9220",
      "DL1PD6040",
      "DL1PE0441",
      "DL1PD9582",
      "DL51GD8543",
      "DL1PD6010",
      "DL1PD5164",
      "DL51EV3204",
      "DL51GD9033"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL1PD7898",
      "DL51EV3250",
      "DL1PD8456",
      "DL1PD4237",
      "DL51GD3329",
      "DL1PD5162",
      "DL1PD5203",
      "DL51EV3792",
      "DL1PD6848",
      "DL1PD7916",
      "DL1PD4154",
      "DL1PD8198",
      "DL51GD4042",
      "DL1PD8215",
      "DL51GD8909"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL1PD7535",
      "DL51GD2197",
      "DL1PD4705",
      "DL51GD2865",
      "DL51GD8441",
      "DL51GD2358",
      "DL51GD8600",
      "DL51GD3283",
      "DL1PD8213",
      "DL1PD9559",
      "DL1PD8302",
      "DL51GD3924",
      "DL1PD9537",
      "DL1PD4095",
      "DL1PD4982"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL51EV2058",
      "DL1PD5376",
      "DL1PD8847",
      "DL51EV2522",
      "DL51EV9781",
      "DL51GD3065",
      "DL51GD9059",
      "DL1PD8730",
      "DL51EV3609",
      "DL51EV1631",
      "DL1PD9040",
      "DL1PD7595",
      "DL1PD9968",
      "DL51EV0821",
      "DL1PD4331"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL51EV0448",
      "DL1PD8330",
      "DL51GD2643",
      "DL51GD2203",
      "DL51EV3583",
      "DL1PD8936",
      "DL1PD8375",
      "DL51GD3182",
      "DL1PD7400",
      "DL1PD5065",
      "DL1PD8430",
      "DL1PD4973",
      "DL51EV1762",
      "DL1PD5668",
      "DL1PD8376"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL51EV3307",
      "DL1PD8252",
      "DL51GD9062",
      "DL51GD8523",
      "DL51GD8936",
      "DL51EV2554",
      "DL1PD8357",
      "DL1PD4277",
      "DL1PD8184",
      "DL1PD8499",
      "DL1PD7574",
      "DL1PD9915",
      "DL1PD6086",
      "DL1PD8982",
      "DL1PD8182"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL1PD5946",
      "DL1PD7564",
      "DL51EV3031",
      "DL1PD8854",
      "DL1PD5342",
      "DL51EV1660",
      "DL51EV1759",
      "DL51GD2534",
      "DL1PD7367",
      "DL1PD7556",
      "DL1PD4904",
      "DL1PD4530",
      "DL1PD8326",
      "DL1PD5346",
      "DL1PD5245"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL51GD4237",
      "DL51GD2268",
      "DL1PD7554",
      "DL51GD3231",
      "DL1PD8026",
      "DL1PD6074",
      "DL1PD5804",
      "DL1PD5702",
      "DL51GD2942",
      "DL1PD6162",
      "DL1PD8761",
      "DL1PD8821",
      "DL1PD6113",
      "DL1PD5397",
      "DL1PD5911"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL1PD4537",
      "DL1PD5939",
      "DL1PD8263",
      "DL51GD2906",
      "DL51GD2604",
      "DL1PD8780",
      "DL1PE0485",
      "DL51GD3300",
      "DL1PD5976",
      "DL1PD7526",
      "DL1PD8876",
      "DL1PD8300",
      "DL1PD6035",
      "DL1PD5246",
      "DL1PD5925"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL1PD5735",
      "DL1PD5212",
      "DL1PD6446",
      "DL1PD5967",
      "DL51GD2210",
      "DL1PD5974",
      "DL1PD5274",
      "DL1PD5637",
      "DL1PD5776",
      "DL51EV9769",
      "DL51GD9064",
      "DL1PD8406",
      "DL1PD5150",
      "DL1PD5145",
      "DL51EV3742"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL1PD6163",
      "DL51EV1069",
      "DL51GD8728",
      "DL51EV0861",
      "DL51GD8537",
      "DL51EV0957",
      "DL51EV9738",
      "DL51EV9703",
      "DL51GD8760",
      "DL51GD3372",
      "DL51EV1061",
      "DL51GD8516",
      "DL1PD6774",
      "DL51EV1127",
      "DL1PD5465"
    ]
  },
  {
    "operation_date": "2026-11-18",
    "vehicle_list": [
      "DL51EV9709",
      "DL51GD8945",
      "DL1PD4301"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL1PD4960",
      "DL1PD4760",
      "DL1PD4878",
      "DL1PD5536",
      "DL51GD2303",
      "DL51GD2321",
      "DL1PD5992",
      "DL51GD2851",
      "DL51GD9529",
      "DL51GD9063",
      "DL1PE0171",
      "DL1PD5174",
      "DL1PD5190",
      "DL1PD5984",
      "DL1PD9429"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL51GD2197",
      "DL51GD9161",
      "DL51GD9659",
      "DL51GD3221",
      "DL51EV1517",
      "DL1PD8947",
      "DL1PD8958",
      "DL1PD8737",
      "DL1PD5418",
      "DL1PD9896",
      "DL1PD4565",
      "DL51EV3155",
      "DL1PD8903",
      "DL1PD6016",
      "DL1PD5761"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL1PD5699",
      "DL1PD8344",
      "DL1PD5704",
      "DL1PD8324",
      "DL51GD9009",
      "DL51EV3177",
      "DL51GD3254",
      "DL1PD5681",
      "DL1PD8360",
      "DL1PD8730",
      "DL51GD9021",
      "DL1PD5792",
      "DL51GD9017",
      "DL51EV2501",
      "DL51GD9663"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL51GD9610",
      "DL1PD8244",
      "DL1PD5231",
      "DL51EV0674",
      "DL1PD4986",
      "DL1PD4188",
      "DL51GD9012",
      "DL51GD9084",
      "DL51GD2546",
      "DL51GD2991",
      "DL1PD4842",
      "DL1PD8460",
      "DL1PD5515",
      "DL51GD3188",
      "DL1PD8784"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL1PD5501",
      "DL51GD3130",
      "DL1PD5415",
      "DL51EV2043",
      "DL1PE0379",
      "DL1PD5553",
      "DL1PD5752",
      "DL1PD5431",
      "DL51EV9706",
      "DL51EV8634",
      "DL1PD5468",
      "DL51GD9094",
      "DL51EV3552",
      "DL1PD4803",
      "DL51GD9678"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL1PD5705",
      "DL51GD8935",
      "DL1PD9984",
      "DL1PD6015",
      "DL1PD5505",
      "DL51EV3307",
      "DL1PD8450",
      "DL1PD4664",
      "DL1PD6019",
      "DL1PD5892",
      "DL51GD2268",
      "DL1PD8287",
      "DL51GD4210",
      "DL1PD5098",
      "DL1PD4306"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL1PD5886",
      "DL51GD3300",
      "DL1PD5907",
      "DL1PD8915",
      "DL1PD6943",
      "DL1PD5767",
      "DL1PD8306",
      "DL51EV2505",
      "DL1PD5091",
      "DL1PD6343",
      "DL1PD4984",
      "DL1PD5621",
      "DL1PD8932",
      "DL1PD5995",
      "DL51EV3560"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL51GD9007",
      "DL1PD4251",
      "DL1PD5644",
      "DL1PD5514",
      "DL51EV0520",
      "DL1PD6046",
      "DL1PD6062",
      "DL1PD6116",
      "DL1PD8477",
      "DL1PD8703",
      "DL51EV0830",
      "DL1PD8319",
      "DL1PD5499",
      "DL1PD6108",
      "DL1PD8879"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL1PD5985",
      "DL51GD9060",
      "DL51GD2239",
      "DL1PD5157",
      "DL1PD8817",
      "DL1PD4273",
      "DL1PD5938",
      "DL51GD9081",
      "DL1PD8333",
      "DL51GD2313",
      "DL51GD9077",
      "DL51GD8974",
      "DL1PD8288",
      "DL1PD8775",
      "DL51GD8576"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL1PD7811",
      "DL1PD6025",
      "DL1PD8922",
      "DL1PD5997",
      "DL51GD9079",
      "DL1PD4612",
      "DL51EV3193",
      "DL1PD8310",
      "DL1PD4248",
      "DL1PD5698",
      "DL1PD8208",
      "DL1PD6053",
      "DL1PD5446",
      "DL1PD6113",
      "DL1PD8577"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL1PD8849",
      "DL1PD4733",
      "DL51EV0447",
      "DL1PD8952",
      "DL1PE0159",
      "DL1PD8226",
      "DL51GD2554",
      "DL51EV3796",
      "DL1PD7354",
      "DL51GD8936",
      "DL1PD8180",
      "DL1PD4603",
      "DL1PD5088",
      "DL51GD8993",
      "DL51GD2694"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL1PD9888",
      "DL51GD9565",
      "DL51EV3384",
      "DL1PD9840",
      "DL1PD5314",
      "DL51GD9099",
      "DL1PD8251",
      "DL1PD4321",
      "DL1PD6442",
      "DL1PD8369",
      "DL51EV0986",
      "DL1PD4950",
      "DL1PD6051",
      "DL1PD6125",
      "DL51GD8969"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL1PD5452",
      "DL1PE0199",
      "DL1PD6028",
      "DL51GD2984",
      "DL1PD8807",
      "DL1PD4510",
      "DL1PD5573",
      "DL1PD8783",
      "DL51GD8467",
      "DL1PD4687",
      "DL1PD6428",
      "DL51GD9040",
      "DL51EV3788",
      "DL1PD5183",
      "DL1PD9511"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL1PD5302",
      "DL1PD8466",
      "DL51EV3618",
      "DL51GD8525",
      "DL51GD9757",
      "DL51EV8718",
      "DL1PD4705",
      "DL1PD7361",
      "DL1PD5686",
      "DL1PD5129",
      "DL1PD7547",
      "DL51GD2249",
      "DL51GD9615",
      "DL1PD5272",
      "DL1PD4674"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL1PD8887",
      "DL1PD5614",
      "DL1PD5943",
      "DL51GD9047",
      "DL1PD8300",
      "DL1PD8304",
      "DL51EV9074",
      "DL1PD8258",
      "DL1PD8769",
      "DL1PD6043",
      "DL1PD9973",
      "DL1PD8320",
      "DL1PD5263",
      "DL1PD4369",
      "DL1PD5640"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL1PD5112",
      "DL1PD4968",
      "DL1PD4277",
      "DL1PD5406",
      "DL1PD8492",
      "DL1PD5236",
      "DL51EV0123",
      "DL1PD8257",
      "DL1PD6123",
      "DL1PD5932",
      "DL51GD4237",
      "DL51GD2910",
      "DL1PD8780",
      "DL1PD5975",
      "DL51EV0298"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL51EV3145",
      "DL1PD5936",
      "DL51GD8686",
      "DL1PD5880",
      "DL1PD7982",
      "DL51EV3851",
      "DL51GD8709",
      "DL1PD5437",
      "DL51EV0851",
      "DL51GD2289",
      "DL1PD5757",
      "DL1PD5204",
      "DL51EV3154",
      "DL1PD8885",
      "DL1PD4648"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL1PD6063",
      "DL1PE0366",
      "DL1PD6117",
      "DL1PD5389",
      "DL1PD4352",
      "DL1PD5810",
      "DL1PD7622",
      "DL1PD9727",
      "DL51GD9029",
      "DL1PD5432",
      "DL1PD4712",
      "DL1PD8302",
      "DL1PD8309",
      "DL1PD4353",
      "DL1PD6157"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL1PD8694",
      "DL51EV9642",
      "DL51GD3348",
      "DL1PD4602",
      "DL51EV3343",
      "DL1PE0206",
      "DL1PD8279",
      "DL51EV3537",
      "DL1PD8290",
      "DL1PD8397",
      "DL51GD2631",
      "DL1PD5132",
      "DL51GD9003",
      "DL51GD8719",
      "DL51GD2544"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL1PD8425",
      "DL1PD6002",
      "DL1PD4919",
      "DL1PD5896",
      "DL1PD9655",
      "DL51EV0895",
      "DL1PD4716",
      "DL1PD8725",
      "DL1PD4882",
      "DL51EV9753",
      "DL1PD4855",
      "DL1PD8938",
      "DL1PD5325",
      "DL1PD8457",
      "DL51GD9033"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL1PD8159",
      "DL1PD6199",
      "DL1PD5496",
      "DL1PD4697",
      "DL1PD5670",
      "DL1PD4256",
      "DL1PD6034",
      "DL1PD6219",
      "DL51EV3533",
      "DL51GD3226",
      "DL51GD9055",
      "DL1PD6452",
      "DL51EV3036",
      "DL1PD4561",
      "DL51GD2966"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL51GD9672",
      "DL1PD9259",
      "DL51EV1622",
      "DL1PD6012",
      "DL1PD9058",
      "DL1PD5140",
      "DL1PD7517",
      "DL1PD6071",
      "DL1PD4284",
      "DL1PD6128",
      "DL51EV2066",
      "DL1PD5711",
      "DL1PD5750",
      "DL1PD8443",
      "DL51GD4229"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL1PD6358",
      "DL1PD4816",
      "DL1PD9859",
      "DL51GD2578",
      "DL1PD4706",
      "DL1PD5909",
      "DL1PD4728",
      "DL51EV9947",
      "DL1PD8504",
      "DL1PD8857",
      "DL51GD9092",
      "DL1PD5349",
      "DL51EV3590",
      "DL1PD8229",
      "DL51EV0802"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL51EV4051",
      "DL1PD5979",
      "DL51EV0491",
      "DL1PD7928",
      "DL1PD5281",
      "DL1PD8744",
      "DL51GD2971",
      "DL1PD4884",
      "DL51EV3105",
      "DL1PD5247",
      "DL51GD2604",
      "DL1PD8185",
      "DL1PD5151",
      "DL1PD8845",
      "DL1PD8240"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL1PD6052",
      "DL51GD9056",
      "DL1PD9486",
      "DL1PD8722",
      "DL51EV3175",
      "DL51EV0203",
      "DL1PD4844",
      "DL1PD8330",
      "DL1PD9560",
      "DL1PD8909",
      "DL1PD5154",
      "DL51GD9096",
      "DL1PD9778",
      "DL51GD8417",
      "DL1PD4355"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL1PD4920",
      "DL51GD9089",
      "DL51GD3347",
      "DL1PD8189",
      "DL51GD9519",
      "DL1PD8638",
      "DL51EV3705",
      "DL1PD4615",
      "DL1PD8212",
      "DL51GD2214",
      "DL1PD5696",
      "DL1PD4315",
      "DL1PD5942",
      "DL1PD4186",
      "DL51GD9726"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL1PD6017",
      "DL1PD7538",
      "DL51EV3107",
      "DL1PD7888",
      "DL1PD4608",
      "DL51GD2068",
      "DL1PD6137",
      "DL51EV3034",
      "DL1PD4747",
      "DL1PD8774",
      "DL1PD5836",
      "DL1PD5338",
      "DL1PD4482",
      "DL51GD8924",
      "DL1PD5882"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL51GD2260",
      "DL1PD9883",
      "DL1PD9887",
      "DL1PD4847",
      "DL1PD8146",
      "DL1PD8354",
      "DL1PD4227",
      "DL1PD4989",
      "DL1PD8825",
      "DL51EV1754",
      "DL1PD4723",
      "DL1PD4368",
      "DL51GD9284",
      "DL1PD4346",
      "DL1PD8799"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL1PD6069",
      "DL1PD5181",
      "DL1PD7542",
      "DL51GD9044",
      "DL1PD6708",
      "DL1PD8826",
      "DL1PD6050",
      "DL51GD9075",
      "DL51GD3744",
      "DL1PD9656",
      "DL1PD5162",
      "DL1PD8284",
      "DL1PD4594",
      "DL1PD5012",
      "DL1PD8448"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL1PD4832",
      "DL51EV3553",
      "DL1PD4839",
      "DL51GD9696",
      "DL1PD5712",
      "DL1PD6067",
      "DL1PD8379",
      "DL1PD4194",
      "DL51GD9042",
      "DL51GD2148",
      "DL1PD5336",
      "DL51EV0884",
      "DL1PD5470",
      "DL1PD5643",
      "DL1PD7917"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL1PD6134",
      "DL51EV0897",
      "DL1PD5649",
      "DL1PD6110",
      "DL1PD9093",
      "DL1PD8281",
      "DL1PD5462",
      "DL1PD4479",
      "DL51EV0816",
      "DL1PD5135",
      "DL51EV1439",
      "DL51EV3555",
      "DL51GD8903",
      "DL1PD5908",
      "DL1PD8315"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL51EV3723",
      "DL51EV3062",
      "DL51EV2058",
      "DL1PD8459",
      "DL51GD2294",
      "DL51GD3170",
      "DL1PD6061",
      "DL51GD2931",
      "DL1PD6107",
      "DL1PD5474",
      "DL51EV0231",
      "DL1PD6154",
      "DL1PD4661",
      "DL1PD6037",
      "DL1PD7528"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL1PD9954",
      "DL1PD8854",
      "DL51GD8532",
      "DL51GD8972",
      "DL51EV1865",
      "DL1PD5428",
      "DL1PD4591",
      "DL1PD8421",
      "DL1PD4330",
      "DL1PD8972",
      "DL51EV3245",
      "DL1PD5899",
      "DL51GD9596",
      "DL1PD9552",
      "DL1PD5941"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL1PD4787",
      "DL1PD4463",
      "DL51GD9025",
      "DL1PD4872",
      "DL1PD8661",
      "DL1PD5076",
      "DL1PD9892",
      "DL1PD5960",
      "DL51GD8784",
      "DL51GD2216",
      "DL51EV3708",
      "DL1PD6006",
      "DL1PD7866",
      "DL1PD5337",
      "DL1PD8388"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL51GD8942",
      "DL1PD5831",
      "DL51EV0212",
      "DL51EV9088",
      "DL1PD4749",
      "DL51GD8411",
      "DL51EV0451",
      "DL1PD6001",
      "DL51EV0438",
      "DL1PD7546",
      "DL1PD7885",
      "DL1PD8413",
      "DL1PD5137",
      "DL1PD4638",
      "DL51GD2253"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL51EV0184",
      "DL51GD8606",
      "DL1PD8305",
      "DL51EV1840",
      "DL51GD8994",
      "DL1PD4085",
      "DL1PD4891",
      "DL51GD9059",
      "DL1PD7923",
      "DL51GD8917",
      "DL51EV3358",
      "DL1PD4197",
      "DL1PD5330",
      "DL1PD8114",
      "DL51EV9891"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL1PD4357",
      "DL51GD9554",
      "DL1PD5869",
      "DL1PD5373",
      "DL1PD4811",
      "DL51GD9039",
      "DL1PD4630",
      "DL1PD6849",
      "DL1PD6038",
      "DL51GD9074",
      "DL1PD4600",
      "DL1PD5894",
      "DL51EV0821",
      "DL1PD5893",
      "DL51EV3746"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL1PD4453",
      "DL51EV1706",
      "DL51GD2332",
      "DL51GD2257",
      "DL1PD8255",
      "DL1PD9165",
      "DL1PD5944",
      "DL1PD7535",
      "DL51GD2243",
      "DL1PD5395",
      "DL1PD4776",
      "DL51EV2521",
      "DL1PD7491",
      "DL1PD4793",
      "DL1PD8471"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL51GD8919",
      "DL51GD9013",
      "DL51GD8795",
      "DL51GD9206",
      "DL51EV9875",
      "DL51EV0154",
      "DL1PD4676",
      "DL1PD6752",
      "DL1PD4750",
      "DL1PD4129",
      "DL1PD6126",
      "DL1PD8328",
      "DL1PD5910",
      "DL1PD6270",
      "DL1PD4489"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL51GD9057",
      "DL1PD6089",
      "DL1PD5895",
      "DL51GD8584",
      "DL1PD8326",
      "DL1PD5178",
      "DL1PD8337",
      "DL1PD8833",
      "DL1PD8935",
      "DL1PD4667",
      "DL51EV3538",
      "DL1PD8485",
      "DL1PD9559",
      "DL1PD6088",
      "DL51GD2908"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL51EV9953",
      "DL51EV3701",
      "DL1PD7650",
      "DL1PD6041",
      "DL1PD4742",
      "DL1PD6269",
      "DL1PD9978",
      "DL1PD6136",
      "DL51GD8498",
      "DL1PD4913",
      "DL1PD5326",
      "DL1PD5488",
      "DL51GD3349",
      "DL1PD5821",
      "DL1PD8876"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL1PD6144",
      "DL1PD5838",
      "DL1PD6453",
      "DL1PD8241",
      "DL1PD6378",
      "DL1PD6030",
      "DL1PD6377",
      "DL51GD3318",
      "DL1PD4769",
      "DL1PD5872",
      "DL51EV3209",
      "DL1PD5376",
      "DL1PD4837",
      "DL51EV9926",
      "DL51GD2254"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL1PD8809",
      "DL1PD5381",
      "DL1PD6008",
      "DL51EV2517",
      "DL1PD5912",
      "DL51EV0829",
      "DL1PD6393",
      "DL1PD6395",
      "DL51EV1849",
      "DL51EV3126",
      "DL1PD4833",
      "DL1PD6003",
      "DL51GD2959",
      "DL1PD6060",
      "DL1PD6042"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL1PD6368",
      "DL1PD8680",
      "DL1PD4554",
      "DL1PD5278",
      "DL1PD6135",
      "DL51GD2616",
      "DL1PD6005",
      "DL1PD6129",
      "DL51GD3134",
      "DL1PD5816",
      "DL1PD5578",
      "DL1PD5083",
      "DL51GD2610",
      "DL1PD5256",
      "DL51GD2527"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL1PD5890",
      "DL1PD4344",
      "DL1PD5905",
      "DL1PD6068",
      "DL1PD7486",
      "DL51GD2914",
      "DL1PD5161",
      "DL1PD5194",
      "DL1PD5287",
      "DL1PD5929",
      "DL51GD2389",
      "DL1PD4340",
      "DL1PD5959",
      "DL1PD6010",
      "DL1PD5144"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL1PD6104",
      "DL1PD5690",
      "DL1PD5042",
      "DL1PD5242",
      "DL1PD6127",
      "DL1PD5789",
      "DL1PD4317",
      "DL1PD9966",
      "DL1PD5323",
      "DL1PD7943",
      "DL51GD2310",
      "DL51GD2016",
      "DL51GD2790",
      "DL1PD4302",
      "DL51EV3191"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL1PE0145",
      "DL1PD8739",
      "DL51GD2537",
      "DL51EV3742",
      "DL51GD3114",
      "DL1PD6768",
      "DL1PD5998",
      "DL1PD5947",
      "DL1PD5271",
      "DL51GD2906",
      "DL1PD5124",
      "DL1PD7526",
      "DL1PD5120",
      "DL1PD6045",
      "DL51EV1548"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL51EV3747",
      "DL1PE0296",
      "DL1PD4604",
      "DL51GD4270",
      "DL1PD8863",
      "DL1PD8336",
      "DL1PD5116",
      "DL1PD8800",
      "DL1PD5600",
      "DL1PD5067",
      "DL51EV3764",
      "DL1PD4926",
      "DL1PD7558",
      "DL1PD9809",
      "DL51EV3549"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL1PD8781",
      "DL1PD8331",
      "DL1PD8380",
      "DL51EV3157",
      "DL1PD7502",
      "DL1PD6164",
      "DL51GD9088",
      "DL1PE0141",
      "DL1PD4598",
      "DL1PD5616",
      "DL1PD5466",
      "DL51EV3176",
      "DL1PD8709",
      "DL1PE0146",
      "DL1PD5657"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL1PD8743",
      "DL51GD8692",
      "DL1PD8535",
      "DL51GD2123",
      "DL1PD4333",
      "DL51GD9031",
      "DL51EV8669",
      "DL1PD4650",
      "DL1PD5881",
      "DL51EV1866",
      "DL1PD5049",
      "DL1PD4289",
      "DL1PD9466",
      "DL1PD8378",
      "DL1PD8785"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL1PD5074",
      "DL1PD8227",
      "DL51GD8781",
      "DL51GD9053",
      "DL1PD8234",
      "DL51EV3950",
      "DL51GD8523",
      "DL51GD2365",
      "DL1PD9937",
      "DL1PD4673",
      "DL51GD9250",
      "DL1PD7536",
      "DL51GD8514",
      "DL51GD3303",
      "DL1PD8323"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL1PD8579",
      "DL51GD4046",
      "DL1PD4245",
      "DL51GD2223",
      "DL51GD8415",
      "DL1PD8550",
      "DL1PD8806",
      "DL1PD8816",
      "DL1PD9580",
      "DL51GD2518",
      "DL51EV2585",
      "DL51EV1794",
      "DL51EV8685",
      "DL1PD5023",
      "DL1PD8732"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL51EV3143",
      "DL51EV9771",
      "DL1PD8350",
      "DL1PD4580",
      "DL1PD5293",
      "DL51GD3105",
      "DL51EV3770",
      "DL51GD8518",
      "DL51EV3736",
      "DL1PD5777",
      "DL1PD5945",
      "DL51GD2210",
      "DL51GD8948",
      "DL51GD3369",
      "DL1PD8592"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL1PD8353",
      "DL1PD8560",
      "DL51GD2282",
      "DL1PD8463",
      "DL1PD8468",
      "DL1PD9975",
      "DL1PD4659",
      "DL51GD2825",
      "DL1PD8225",
      "DL1PD9905",
      "DL1PD8218",
      "DL51EV2525",
      "DL1PD8368",
      "DL51GD8739",
      "DL51GD3142"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL1PD8767",
      "DL1PD8362",
      "DL51EV2022",
      "DL51GD2323",
      "DL1PD8884",
      "DL51GD9093",
      "DL1PD8821",
      "DL1PE0134",
      "DL51EV3112",
      "DL1PD5788",
      "DL51EV3739",
      "DL51EV2633",
      "DL1PD5845",
      "DL1PD5313",
      "DL51GD2252"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL1PD8976",
      "DL1PD8750",
      "DL51EV0143",
      "DL51EV3125",
      "DL1PD8157",
      "DL1PD7938",
      "DL51GD9097",
      "DL51GD2599",
      "DL51EV3319",
      "DL51GD1496",
      "DL51GD8568",
      "DL1PD9789",
      "DL1PD8442",
      "DL1PD8219",
      "DL51EV3834"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL1PD5667",
      "DL51GD3115",
      "DL1PD9666",
      "DL1PD8864",
      "DL1PD7920",
      "DL51EV0534",
      "DL51GD4293",
      "DL51GD2979",
      "DL1PD5911",
      "DL1PD4916",
      "DL1PD5604",
      "DL1PD5630",
      "DL51EV3011",
      "DL1PD4859",
      "DL1PD8269"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL51EV1723",
      "DL1PD9678",
      "DL1PD7954",
      "DL51EV3149",
      "DL51EV3136",
      "DL1PD9080",
      "DL1PD9535",
      "DL51EV3138",
      "DL1PD5870",
      "DL1PE0406",
      "DL1PD7337",
      "DL1PD6872",
      "DL51GD2691",
      "DL1PD6174",
      "DL1PD9635"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL1PD6178",
      "DL1PD8734",
      "DL51EV3583",
      "DL51EV3259",
      "DL1PD8906",
      "DL1PD8182",
      "DL1PD6035",
      "DL1PD8289",
      "DL1PD8634",
      "DL1PD7898",
      "DL1PD4274",
      "DL51GD2342",
      "DL51GD2689",
      "DL1PD5265",
      "DL51EV9519"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL1PD4429",
      "DL1PD7487",
      "DL1PD8280",
      "DL1PD8375",
      "DL1PD8831",
      "DL51GD9002",
      "DL1PD4161",
      "DL1PD5883",
      "DL1PD8247",
      "DL1PD5888",
      "DL1PD8427",
      "DL51GD2550",
      "DL1PD7556",
      "DL51EV3067",
      "DL1PD9005"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL51GD8909",
      "DL1PD5203",
      "DL51GD2520",
      "DL1PD8361",
      "DL51GD2255",
      "DL51GD8672",
      "DL51GD2635",
      "DL1PD5913",
      "DL51GD9014",
      "DL51EV1875",
      "DL1PD4982",
      "DL1PD9965",
      "DL51GD8756",
      "DL51GD2376",
      "DL1PD6848"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL51EV2559",
      "DL1PD9570",
      "DL1PD4331",
      "DL1PD8920",
      "DL1PD5795",
      "DL51EV9950",
      "DL51GD9068",
      "DL51GD8512",
      "DL51EV9718",
      "DL51GD2857",
      "DL51GD9202",
      "DL51GD3372",
      "DL1PD5106",
      "DL1PD8077",
      "DL51EV3721"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL1PD8259",
      "DL1PD4208",
      "DL1PD5479",
      "DL51GD8963",
      "DL1PD8837",
      "DL1PD8314",
      "DL51EV1660",
      "DL1PD5329",
      "DL51GD8588",
      "DL1PD5342",
      "DL1PD6834",
      "DL1PD9922",
      "DL51EV1688",
      "DL51EV3674",
      "DL1PD4973"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL51GD8789",
      "DL1PD9854",
      "DL1PD9903",
      "DL51GD2261",
      "DL51GD2224",
      "DL1PD6073",
      "DL51GD9085",
      "DL1PD8979",
      "DL1PD5702",
      "DL51EV1496",
      "DL1PD5948",
      "DL1PD7533",
      "DL1PD5833",
      "DL51GD2576",
      "DL51EV3785"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL1PD5974",
      "DL1PD7574",
      "DL1PD4589",
      "DL51EV9773",
      "DL1PD4525",
      "DL1PD5450",
      "DL51GD2952",
      "DL1PD8358",
      "DL1PD8013",
      "DL1PD8198",
      "DL1PD6168",
      "DL51GD3186",
      "DL51GD9005",
      "DL1PD6059",
      "DL1PD5166"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL1PD5920",
      "DL51GD4281",
      "DL1PD5779",
      "DL1PD8908",
      "DL51GD3500",
      "DL1PD5928",
      "DL1PD8865",
      "DL1PD7498",
      "DL1PD6173",
      "DL51GD2548",
      "DL1PD7530",
      "DL1PD5273",
      "DL1PD7578",
      "DL51EV3284",
      "DL1PD5964"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL1PD8343",
      "DL1PD5485",
      "DL1PD8563",
      "DL51GD2547",
      "DL1PD8364",
      "DL51GD2248",
      "DL1PD5861",
      "DL1PD5133",
      "DL1PD5914",
      "DL51GD2284",
      "DL1PD8243",
      "DL1PD6148",
      "DL1PD5653",
      "DL1PD8856",
      "DL1PD5930"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL1PD8927",
      "DL1PD5906",
      "DL1PD5925",
      "DL1PD8438",
      "DL1PD7154",
      "DL1PD5212",
      "DL1PD5014",
      "DL1PD5245",
      "DL1PD6234",
      "DL1PD5735",
      "DL1PD5110",
      "DL1PD4993",
      "DL1PD5146",
      "DL1PD8747",
      "DL1PD5375"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL1PD5068",
      "DL51EV1069",
      "DL51GD8728",
      "DL51EV9781",
      "DL51EV0957",
      "DL51GD8531",
      "DL51EV0861",
      "DL51GD8956",
      "DL51EV9784",
      "DL51EV0952",
      "DL51EV9610",
      "DL51EV1061",
      "DL51GD8622",
      "DL51EV9768",
      "DL51GD3132"
    ]
  },
  {
    "operation_date": "2026-11-19",
    "vehicle_list": [
      "DL51GD8409"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PD4960",
      "DL1PD4844",
      "DL1PD4884",
      "DL1PD5536",
      "DL51EV0447",
      "DL51GD9659",
      "DL1PD9568",
      "DL1PD5992",
      "DL1PD4832",
      "DL51GD2303",
      "DL51GD9663",
      "DL51GD2240",
      "DL51GD2207",
      "DL51GD2321",
      "DL51GD9012"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PD5704",
      "DL51GD9565",
      "DL1PD5984",
      "DL51EV3746",
      "DL1PD8752",
      "DL1PD4769",
      "DL51GD3221",
      "DL1PD8947",
      "DL1PD5485",
      "DL1PD4565",
      "DL51EV1665",
      "DL1PD8958",
      "DL1PD5761",
      "DL51EV3014",
      "DL1PD5705"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PD9908",
      "DL1PD5639",
      "DL1PD9616",
      "DL1PD4188",
      "DL1PD8210",
      "DL1PD5221",
      "DL51GD9678",
      "DL1PD5681",
      "DL1PD8330",
      "DL1PD8903",
      "DL1PD8344",
      "DL51GD2604",
      "DL1PD5765",
      "DL1PD7517",
      "DL51GD9099"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PD4986",
      "DL51EV0830",
      "DL51GD2546",
      "DL51GD9161",
      "DL51EV2565",
      "DL51GD9084",
      "DL1PD5515",
      "DL51GD9799",
      "DL1PD6016",
      "DL1PD5431",
      "DL51GD2038",
      "DL51GD2285",
      "DL1PD4842",
      "DL1PD8804",
      "DL1PD5886"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PD9891",
      "DL51GD2691",
      "DL1PD5892",
      "DL51GD9529",
      "DL1PD6351",
      "DL1PD4306",
      "DL51EV3280",
      "DL1PD4803",
      "DL1PD5468",
      "DL1PD5190",
      "DL1PD8784",
      "DL51EV3722",
      "DL1PD5124",
      "DL1PD8218",
      "DL51EV9756"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PD6044",
      "DL51GD9063",
      "DL1PD5553",
      "DL51EV0298",
      "DL1PD5851",
      "DL51GD8935",
      "DL1PD8761",
      "DL1PD4856",
      "DL51EV3742",
      "DL51EV9987",
      "DL1PD6844",
      "DL51GD3260",
      "DL51GD2518",
      "DL1PE0165",
      "DL1PD5076"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PD8760",
      "DL1PD5907",
      "DL1PD4984",
      "DL51EV1875",
      "DL1PD5699",
      "DL51EV2505",
      "DL1PD5644",
      "DL1PD8915",
      "DL1PD5499",
      "DL51GD9088",
      "DL1PD7501",
      "DL1PD5452",
      "DL51GD9003",
      "DL1PD8932",
      "DL1PD6062"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PD8334",
      "DL51EV0895",
      "DL1PD5833",
      "DL1PD8807",
      "DL1PD5514",
      "DL1PD5132",
      "DL1PD8326",
      "DL1PD6110",
      "DL1PD5985",
      "DL1PD8319",
      "DL1PD5446",
      "DL51EV0816",
      "DL1PD5997",
      "DL51GD9092",
      "DL1PD8226"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PD5614",
      "DL1PD8245",
      "DL1PD5698",
      "DL1PD8967",
      "DL1PD4251",
      "DL51GD4232",
      "DL1PD4737",
      "DL1PD4248",
      "DL1PD4612",
      "DL51EV0451",
      "DL51GD2258",
      "DL1PD5157",
      "DL1PD6019",
      "DL51GD9081",
      "DL1PD5604"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PD8452",
      "DL51GD2984",
      "DL1PD9944",
      "DL1PD5022",
      "DL1PD5573",
      "DL51GD9040",
      "DL1PD4733",
      "DL1PD5930",
      "DL51EV3677",
      "DL51GD4210",
      "DL51EV1536",
      "DL1PD6053",
      "DL1PD5088",
      "DL51GD2694",
      "DL1PD9942"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PD8409",
      "DL1PD5112",
      "DL1PD5936",
      "DL51GD9031",
      "DL1PD4272",
      "DL1PD4950",
      "DL1PD8952",
      "DL51GD8576",
      "DL1PD6015",
      "DL1PD8251",
      "DL1PD7811",
      "DL51GD9075",
      "DL1PD8234",
      "DL51GD8993",
      "DL51GD8530"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PE0159",
      "DL1PD4831",
      "DL1PD7354",
      "DL1PD6116",
      "DL1PD8421",
      "DL51GD9284",
      "DL1PD8369",
      "DL1PD6453",
      "DL1PD4510",
      "DL51GD2554",
      "DL51GD9097",
      "DL1PD5236",
      "DL51GD2239",
      "DL1PD6042",
      "DL1PD5640"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL51EV3384",
      "DL1PD8378",
      "DL51GD8969",
      "DL1PD8833",
      "DL1PD9789",
      "DL1PD5314",
      "DL1PE0146",
      "DL1PD6025",
      "DL1PD6027",
      "DL51EV0676",
      "DL1PD8769",
      "DL1PD5943",
      "DL1PD4603",
      "DL1PD6028",
      "DL1PD8797"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PD8740",
      "DL1PD8280",
      "DL51GD8525",
      "DL1PE0154",
      "DL1PD4687",
      "DL51EV0491",
      "DL1PD4705",
      "DL1PD5741",
      "DL1PD8302",
      "DL1PD5129",
      "DL1PD6163",
      "DL1PD6428",
      "DL1PD8466",
      "DL1PD6442",
      "DL51EV3776"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PD5386",
      "DL1PD8285",
      "DL51EV3161",
      "DL1PD5272",
      "DL1PD4674",
      "DL51EV3789",
      "DL1PD5670",
      "DL1PD5406",
      "DL1PD8817",
      "DL1PD6125",
      "DL1PD8279",
      "DL1PD8863",
      "DL1PD5183",
      "DL51GD9757",
      "DL51EV3108"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PD6943",
      "DL1PD6043",
      "DL51GD2631",
      "DL51GD9615",
      "DL51GD8698",
      "DL1PD5932",
      "DL1PD8828",
      "DL1PD8333",
      "DL51EV3562",
      "DL1PD7361",
      "DL51EV3154",
      "DL1PD4968",
      "DL51GD2289",
      "DL1PD4760",
      "DL1PD8448"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PD6784",
      "DL51GD2910",
      "DL51GD8919",
      "DL1PD5896",
      "DL1PD5204",
      "DL51EV1622",
      "DL1PD8520",
      "DL51EV0884",
      "DL51EV3851",
      "DL51GD2279",
      "DL1PD6770",
      "DL1PD5389",
      "DL1PD5711",
      "DL51GD3348",
      "DL1PD7622"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL51EV0851",
      "DL1PD4919",
      "DL1PD6853",
      "DL1PD8065",
      "DL1PD5686",
      "DL1PD5974",
      "DL51GD9044",
      "DL1PD8821",
      "DL1PE0139",
      "DL1PD9809",
      "DL1PD7915",
      "DL1PD8439",
      "DL51EV4177",
      "DL1PD5757",
      "DL1PD4277"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PD4712",
      "DL51GD2521",
      "DL1PD8815",
      "DL1PD8269",
      "DL1PD4855",
      "DL1PD8893",
      "DL51EV3546",
      "DL1PD5975",
      "DL1PD8974",
      "DL1PD8155",
      "DL51GD9074",
      "DL51GD2202",
      "DL51EV0897",
      "DL1PD9973",
      "DL1PD8445"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PD5160",
      "DL1PD4648",
      "DL1PD4788",
      "DL1PD9455",
      "DL1PD9729",
      "DL1PD5883",
      "DL1PD4716",
      "DL1PD8781",
      "DL1PD5325",
      "DL1PD6071",
      "DL1PD7487",
      "DL1PE0624",
      "DL1PD4532",
      "DL51EV9642",
      "DL1PD5906"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PD8290",
      "DL1PD8465",
      "DL51GD3226",
      "DL1PD6358",
      "DL1PD5496",
      "DL51GD2966",
      "DL1PD8350",
      "DL1PD8258",
      "DL1PD5880",
      "DL1PD4321",
      "DL1PD5091",
      "DL1PD9635",
      "DL1PD8723",
      "DL1PD4256",
      "DL1PD5151"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PD4747",
      "DL51GD9596",
      "DL1PD6048",
      "DL1PD4284",
      "DL51EV3378",
      "DL51EV2066",
      "DL51EV0231",
      "DL1PD4697",
      "DL1PD5247",
      "DL1PD5909",
      "DL51GD9206",
      "DL1PD5349",
      "DL1PD4706",
      "DL51GD8911",
      "DL1PD8198"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PD9058",
      "DL1PD4816",
      "DL1PD6199",
      "DL1PD4186",
      "DL1PD4882",
      "DL51GD9059",
      "DL1PD6157",
      "DL1PD6422",
      "DL51EV0493",
      "DL1PD7552",
      "DL1PD8433",
      "DL51GD9007",
      "DL1PD5948",
      "DL51EV2523",
      "DL1PD5750"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL51GD2971",
      "DL51EV3144",
      "DL1PD6746",
      "DL1PD5432",
      "DL1PD8343",
      "DL1PD6002",
      "DL51GD3349",
      "DL1PD5415",
      "DL51GD9610",
      "DL51EV3796",
      "DL1PD8763",
      "DL1PD6177",
      "DL1PD5787",
      "DL1PD4327",
      "DL1PD8195"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL51GD9013",
      "DL51EV3950",
      "DL1PD9949",
      "DL1PD4793",
      "DL51GD2642",
      "DL51GD9089",
      "DL1PD8228",
      "DL1PD6452",
      "DL1PD5437",
      "DL1PD7558",
      "DL51EV3521",
      "DL51GD8417",
      "DL1PD6752",
      "DL1PD9592",
      "DL51GD9096"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PD5814",
      "DL51GD3188",
      "DL1PD5154",
      "DL1PD5882",
      "DL51GD8686",
      "DL1PD5836",
      "DL51EV2517",
      "DL1PD4194",
      "DL1PD6069",
      "DL1PD4355",
      "DL51EV3013",
      "DL1PD8359",
      "DL1PD8253",
      "DL1PD5340",
      "DL51GD3743"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PD5375",
      "DL1PD4315",
      "DL51GD8948",
      "DL1PD5135",
      "DL1PD9005",
      "DL1PD8212",
      "DL1PD6017",
      "DL1PD6003",
      "DL1PD5696",
      "DL1PD6113",
      "DL1PD4989",
      "DL1PD6068",
      "DL1PD6067",
      "DL51GD8972",
      "DL1PD5942"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PD8717",
      "DL1PD5336",
      "DL1PD4346",
      "DL51EV0212",
      "DL1PD8337",
      "DL51GD8924",
      "DL51EV2058",
      "DL1PD4847",
      "DL1PD9566",
      "DL51GD9696",
      "DL1PD5338",
      "DL51EV0408",
      "DL1PD8722",
      "DL1PD6137",
      "DL1PD8831"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PD5581",
      "DL51GD2544",
      "DL1PD8016",
      "DL51EV0438",
      "DL1PD7908",
      "DL51GD2248",
      "DL51GD9025",
      "DL51EV3553",
      "DL1PD4839",
      "DL1PD8357",
      "DL51GD8936",
      "DL1PD5461",
      "DL51GD2862",
      "DL1PD4608",
      "DL1PD5025"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PD6117",
      "DL1PD4581",
      "DL51EV0520",
      "DL1PD5470",
      "DL1PD5931",
      "DL1PD5165",
      "DL1PD9882",
      "DL1PD7956",
      "DL1PD6101",
      "DL1PD5462",
      "DL1PD4594",
      "DL51EV0203",
      "DL1PD5621",
      "DL1PD6134",
      "DL1PD8356"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PD5083",
      "DL1PD4339",
      "DL1PD5012",
      "DL1PD8450",
      "DL1PD6154",
      "DL1PD5229",
      "DL1PD9741",
      "DL1PD5649",
      "DL51GD3170",
      "DL51EV3006",
      "DL1PD5330",
      "DL1PD6107",
      "DL51GD2737",
      "DL51GD9002",
      "DL51EV3131"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PD6377",
      "DL1PD8231",
      "DL1PD5829",
      "DL1PD4661",
      "DL1PD4743",
      "DL51EV3230",
      "DL51EV3718",
      "DL51EV3245",
      "DL1PD9537",
      "DL1PD4851",
      "DL1PD8767",
      "DL1PD4561",
      "DL1PD5856",
      "DL1PD4280",
      "DL51GD8681"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PD4522",
      "DL1PD8379",
      "DL1PD5908",
      "DL1PD4630",
      "DL1PD9109",
      "DL1PD4591",
      "DL51EV3185",
      "DL1PD7981",
      "DL1PD7885",
      "DL1PD6037",
      "DL1PD4975",
      "DL51GD4249",
      "DL51GD4277",
      "DL51EV1826",
      "DL1PD5450"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL51GD9077",
      "DL51GD8568",
      "DL51EV1897",
      "DL1PD7546",
      "DL51GD9672",
      "DL51GD3798",
      "DL1PD4463",
      "DL1PD5137",
      "DL1PD8362",
      "DL51GD9576",
      "DL1PD5231",
      "DL1PD7055",
      "DL1PD4891",
      "DL1PD7884",
      "DL51GD9079"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PD4872",
      "DL1PD5937",
      "DL51GD9042",
      "DL1PD8889",
      "DL1PD8246",
      "DL1PD5337",
      "DL51GD9554",
      "DL1PD7564",
      "DL51GD8994",
      "DL1PD5893",
      "DL51GD4293",
      "DL1PE0298",
      "DL51GD8942",
      "DL1PD5819",
      "DL51EV3878"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PD4273",
      "DL1PD8938",
      "DL1PD5872",
      "DL51GD9055",
      "DL1PD4638",
      "DL51EV0829",
      "DL1PD4602",
      "DL51EV9700",
      "DL1PD8820",
      "DL1PD5668",
      "DL1PD8360",
      "DL1PD5643",
      "DL1PD8567",
      "DL51GD9726",
      "DL1PD7934"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL51EV3123",
      "DL1PD6006",
      "DL1PD4353",
      "DL51GD9039",
      "DL51EV9076",
      "DL1PD4197",
      "DL51EV9747",
      "DL51GD8768",
      "DL1PD4330",
      "DL1PD5273",
      "DL1PD6104",
      "DL51GD8784",
      "DL51GD2278",
      "DL1PD4811",
      "DL51EV9765"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PD4749",
      "DL1PD8703",
      "DL1PD6135",
      "DL1PD4639",
      "DL1PD5278",
      "DL1PD4776",
      "DL51GD8747",
      "DL1PD8236",
      "DL1PD6035",
      "DL51EV1427",
      "DL51EV0143",
      "DL51GD9029",
      "DL51GD8963",
      "DL51GD8622",
      "DL1PD6219"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL51EV0154",
      "DL1PD5944",
      "DL1PD4129",
      "DL51GD9009",
      "DL51GD8606",
      "DL1PD4878",
      "DL1PD6269",
      "DL1PD6136",
      "DL1PD4633",
      "DL51EV2041",
      "DL1PD8846",
      "DL51GD9017",
      "DL1PD5178",
      "DL1PD5959",
      "DL1PD6270"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL51EV3543",
      "DL1PD7528",
      "DL1PD6038",
      "DL1PD6041",
      "DL1PD4742",
      "DL1PD6126",
      "DL51EV3173",
      "DL1PD8328",
      "DL51EV3209",
      "DL1PD5910",
      "DL51GD2332",
      "DL1PD6089",
      "DL51EV3307",
      "DL1PD5895",
      "DL1PD4302"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL51GD2257",
      "DL1PD6004",
      "DL1PD8111",
      "DL1PD5528",
      "DL51GD2908",
      "DL51EV0821",
      "DL51EV3747",
      "DL51GD2261",
      "DL1PD9501",
      "DL1PD6823",
      "DL51GD3369",
      "DL1PD4676",
      "DL1PD5056",
      "DL1PD4965",
      "DL1PD4489"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PD4913",
      "DL1PD8876",
      "DL1PD8315",
      "DL1PD6060",
      "DL1PD5347",
      "DL1PD6011",
      "DL51GD2283",
      "DL1PD5912",
      "DL51GD9057",
      "DL1PD4600",
      "DL1PD7650",
      "DL1PD6008",
      "DL51GD2234",
      "DL1PD7530",
      "DL51GD3300"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL51EV3536",
      "DL51GD2969",
      "DL1PD7491",
      "DL1PD5929",
      "DL1PD4354",
      "DL51EV9992",
      "DL1PD6368",
      "DL1PD6051",
      "DL51GD3148",
      "DL1PD7557",
      "DL1PD6446",
      "DL1PD6005",
      "DL51EV1762",
      "DL1PD5853",
      "DL1PD8842"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PD4344",
      "DL51GD2246",
      "DL1PD8829",
      "DL1PD5952",
      "DL1PD5939",
      "DL1PD5161",
      "DL1PD6142",
      "DL51GD2068",
      "DL1PD9859",
      "DL1PD7617",
      "DL51GD3397",
      "DL1PD5144",
      "DL1PD4554",
      "DL1PD8939",
      "DL1PD6079"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PD8396",
      "DL1PD5693",
      "DL1PD5635",
      "DL1PD7950",
      "DL51GD2385",
      "DL1PD5302",
      "DL1PD5479",
      "DL1PD6097",
      "DL1PD4948",
      "DL1PD9985",
      "DL1PD8229",
      "DL1PD5949",
      "DL1PD7235",
      "DL1PD7214",
      "DL1PD5753"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PD8924",
      "DL1PD7563",
      "DL1PD5979",
      "DL51GD8917",
      "DL1PD8841",
      "DL1PD8342",
      "DL1PD6010",
      "DL1PD5899",
      "DL51GD8518",
      "DL1PD5941",
      "DL1PD5938",
      "DL1PD8235",
      "DL1PD5286",
      "DL1PD8332",
      "DL1PD5264"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PD5999",
      "DL1PD8589",
      "DL1PD6128",
      "DL1PD8429",
      "DL51GD2944",
      "DL1PE0145",
      "DL1PD7444",
      "DL1PD5067",
      "DL51EV1788",
      "DL1PD8773",
      "DL51EV1075",
      "DL1PD5588",
      "DL1PE0303",
      "DL1PD5637",
      "DL1PD5838"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL51GD2790",
      "DL1PD4728",
      "DL51GD3959",
      "DL51EV3739",
      "DL1PD5947",
      "DL1PD5206",
      "DL1PD8358",
      "DL1PD5234",
      "DL51GD3329",
      "DL51EV2559",
      "DL1PD6088",
      "DL51EV9931",
      "DL51GD2293",
      "DL1PD5791",
      "DL1PD5870"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL51EV2009",
      "DL1PD8353",
      "DL1PD5667",
      "DL51GD2284",
      "DL1PE0306",
      "DL1PD7422",
      "DL1PD7448",
      "DL1PD8550",
      "DL51EV4173",
      "DL1PD5100",
      "DL1PD9730",
      "DL1PD8854",
      "DL51GD2134",
      "DL1PD4614",
      "DL51EV1748"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PD7906",
      "DL51EV3196",
      "DL1PD8800",
      "DL1PD4206",
      "DL1PD8247",
      "DL51GD8903",
      "DL51EV3179",
      "DL1PD7929",
      "DL1PD5074",
      "DL1PD5519",
      "DL1PD4665",
      "DL51GD9047",
      "DL1PD7502",
      "DL1PD5391",
      "DL51EV0123"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL51GD8692",
      "DL51GD3134",
      "DL1PD4358",
      "DL1PD8351",
      "DL1PD9609",
      "DL51GD8600",
      "DL1PD8323",
      "DL1PD7385",
      "DL51GD8664",
      "DL1PE0131",
      "DL1PD8189",
      "DL1PD8336",
      "DL1PD8320",
      "DL1PD6100",
      "DL1PE0132"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL51GD3781",
      "DL1PD4785",
      "DL1PD8406",
      "DL1PD4656",
      "DL51GD8726",
      "DL51EV2583",
      "DL1PD5682",
      "DL1PD9976",
      "DL51GD9094",
      "DL1PD5312",
      "DL51EV3780",
      "DL1PD6063",
      "DL51EV0674",
      "DL51GD3971",
      "DL1PD8927"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PD8805",
      "DL51EV1603",
      "DL1PD5042",
      "DL1PD8755",
      "DL51GD3146",
      "DL1PD9612",
      "DL1PD8785",
      "DL51EV2531",
      "DL1PD8418",
      "DL1PD8625",
      "DL51GD9519",
      "DL1PD9918",
      "DL51GD8541",
      "DL51GD9049",
      "DL51GD8615"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL51EV9757",
      "DL1PD5962",
      "DL51EV3705",
      "DL51EV3343",
      "DL51GD2323",
      "DL1PD5569",
      "DL1PD4231",
      "DL1PD4659",
      "DL1PD8845",
      "DL1PD8436",
      "DL51GD3372",
      "DL51EV9891",
      "DL51EV8682",
      "DL51EV3171",
      "DL1PE0117"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PD5904",
      "DL51EV8676",
      "DL1PD6173",
      "DL1PE0147",
      "DL1PD5009",
      "DL1PD6877",
      "DL51EV3560",
      "DL51GD2937",
      "DL1PD8563",
      "DL1PD7484",
      "DL51EV0402",
      "DL51GD3115",
      "DL51EV2636",
      "DL1PD5313",
      "DL1PD8238"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL51GD2825",
      "DL1PD4131",
      "DL1PD8331",
      "DL51GD8949",
      "DL1PD5253",
      "DL1PD8230",
      "DL1PD8425",
      "DL51EV2515",
      "DL51GD9062",
      "DL1PD8554",
      "DL1PD8303",
      "DL1PD7975",
      "DL1PD8241",
      "DL1PD7918",
      "DL1PD5928"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PD8207",
      "DL1PD6379",
      "DL1PD5864",
      "DL51GD2527",
      "DL51GD2252",
      "DL1PD5911",
      "DL1PD8318",
      "DL1PD4628",
      "DL1PD8297",
      "DL1PD8459",
      "DL51EV3581",
      "DL51GD9033",
      "DL1PD8175",
      "DL51EV3125",
      "DL51GD2218"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL51GD8594",
      "DL51GD2613",
      "DL1PD6034",
      "DL1PD7536",
      "DL51GD3500",
      "DL51GD2263",
      "DL1PD6178",
      "DL1PD8149",
      "DL51EV1784",
      "DL1PD8240",
      "DL51GD3174",
      "DL1PD9727",
      "DL1PD7933",
      "DL1PD4126",
      "DL1PD8764"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PD8347",
      "DL1PD6058",
      "DL1PD9562",
      "DL1PD8892",
      "DL51EV1766",
      "DL1PD4799",
      "DL51GD8956",
      "DL1PD9674",
      "DL51EV1519",
      "DL1PD8982",
      "DL51EV2888",
      "DL51GD2148",
      "DL51GD2299",
      "DL51GD2203",
      "DL51EV8634"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PD7337",
      "DL51EV3145",
      "DL1PD8446",
      "DL51GD3186",
      "DL1PD8311",
      "DL51EV2525",
      "DL1PD5803",
      "DL1PD7945",
      "DL1PD7568",
      "DL1PD5596",
      "DL1PD9039",
      "DL1PD5140",
      "DL1PD8182",
      "DL1PD4859",
      "DL51EV3062"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PD8855",
      "DL1PD8349",
      "DL1PD5203",
      "DL1PD6168",
      "DL1PD8304",
      "DL51GD9581",
      "DL51GD9014",
      "DL51GD8908",
      "DL1PD5857",
      "DL51EV0184",
      "DL1PD4208",
      "DL51GD9021",
      "DL51EV3263",
      "DL1PD8624",
      "DL1PD4479"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PD9087",
      "DL51GD3365",
      "DL1PD8865",
      "DL1PD4429",
      "DL51GD9068",
      "DL1PD5492",
      "DL51GD8411",
      "DL1PD9965",
      "DL1PD4331",
      "DL51EV9707",
      "DL1PD9523",
      "DL1PD6070",
      "DL51GD3178",
      "DL1PD8225",
      "DL1PD4119"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PD4619",
      "DL51GD2876",
      "DL1PD8463",
      "DL1PD7595",
      "DL51GD2979",
      "DL1PD8296",
      "DL51GD2865",
      "DL1PD8774",
      "DL51EV2533",
      "DL1PD7262",
      "DL51GD9056",
      "DL51EV1729",
      "DL1PD4973",
      "DL1PD4982",
      "DL1PD8475"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PD8417",
      "DL1PD8837",
      "DL1PD8046",
      "DL51GD9060",
      "DL1PD8361",
      "DL51EV3794",
      "DL1PD5245",
      "DL51GD8415",
      "DL51GD2389",
      "DL1PD5735",
      "DL51EV2544",
      "DL1PD9840",
      "DL51GD2245",
      "DL51EV3039",
      "DL51GD9644"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PD5881",
      "DL1PD8355",
      "DL1PD5418",
      "DL1PD8443",
      "DL1PD5488",
      "DL1PD9894",
      "DL1PD7482",
      "DL51GD3065",
      "DL1PD6072",
      "DL51GD3318",
      "DL51GD2254",
      "DL51GD3246",
      "DL1PD5152",
      "DL51GD2238",
      "DL1PD8732"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PD8413",
      "DL1PD8843",
      "DL1PD8364",
      "DL1PD8244",
      "DL1PD8864",
      "DL1PD5133",
      "DL1PD4366",
      "DL1PD5195",
      "DL51GD2197",
      "DL1PD5397",
      "DL1PD5256",
      "DL1PD8935",
      "DL51EV9519",
      "DL1PD6123",
      "DL1PD8775"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PD6022",
      "DL51EV3948",
      "DL51GD2616",
      "DL1PD7447",
      "DL51GD2569",
      "DL1PD8810",
      "DL1PD8853",
      "DL1PD5995",
      "DL51GD2249",
      "DL1PD6059",
      "DL1PD5976",
      "DL1PD5695",
      "DL1PD5194",
      "DL1PD8185",
      "DL1PD5342"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PD7538",
      "DL1PD8976",
      "DL51GD8974",
      "DL1PD8890",
      "DL51GD2860",
      "DL1PD8310",
      "DL1PD8313",
      "DL1PD4926",
      "DL1PD8273",
      "DL1PD8884",
      "DL1PD4525",
      "DL1PD7526",
      "DL1PD5913",
      "DL1PD5916",
      "DL1PD5284"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PD7778",
      "DL1PD5126",
      "DL1PD5171",
      "DL51EV3618",
      "DL51EV3177",
      "DL1PE0489",
      "DL1PD4485",
      "DL51GD9272",
      "DL1PD6395",
      "DL1PD7938",
      "DL1PD5977",
      "DL51EV3626",
      "DL51EV1069",
      "DL51EV9652",
      "DL51GD8498"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL51EV0861",
      "DL51GD8537",
      "DL51EV9782",
      "DL51GD3231",
      "DL51EV9953",
      "DL51EV0957",
      "DL51EV0952",
      "DL51EV1061",
      "DL51GD2638",
      "DL1PD5780",
      "DL51GD8599",
      "DL1PD6778",
      "DL1PD5989",
      "DL1PE0691",
      "DL1PE0661"
    ]
  },
  {
    "operation_date": "2026-11-20",
    "vehicle_list": [
      "DL1PE0675"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL1PD4960",
      "DL1PD4884",
      "DL1PD4844",
      "DL1PD4778",
      "DL1PD5761",
      "DL51GD2991",
      "DL51GD2944",
      "DL1PD9674",
      "DL51GD9596",
      "DL1PD7444",
      "DL51GD3221",
      "DL1PD5704",
      "DL1PD4832",
      "DL1PD9949",
      "DL51GD9663"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL51GD2589",
      "DL51EV1592",
      "DL1PD8760",
      "DL1PD5992",
      "DL51GD9576",
      "DL51GD2321",
      "DL1PD8947",
      "DL1PD5681",
      "DL51EV3177",
      "DL1PD8927",
      "DL1PD4769",
      "DL1PD5984",
      "DL51GD9678",
      "DL51EV4173",
      "DL1PD5124"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL1PD8973",
      "DL1PD6016",
      "DL51GD9659",
      "DL1PD8195",
      "DL1PD5705",
      "DL1PD4188",
      "DL1PD4986",
      "DL1PD8344",
      "DL51GD9615",
      "DL1PD8215",
      "DL1PD4359",
      "DL1PD5515",
      "DL1PD8889",
      "DL51EV0816",
      "DL51GD2214"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL51GD2546",
      "DL1PD8238",
      "DL51GD2258",
      "DL1PD4842",
      "DL51GD9097",
      "DL1PD5644",
      "DL1PD6367",
      "DL1PD4851",
      "DL1PD6144",
      "DL1PD4878",
      "DL51GD9565",
      "DL51EV8682",
      "DL51GD9799",
      "DL51EV3175",
      "DL1PD4733"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL1PD8784",
      "DL51GD2635",
      "DL1PD8805",
      "DL1PD5468",
      "DL51EV0884",
      "DL51GD9063",
      "DL1PD4803",
      "DL51GD4210",
      "DL51EV9783",
      "DL1PD9788",
      "DL1PD6044",
      "DL51GD8935",
      "DL1PD8909",
      "DL1PD8378",
      "DL1PD8554"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL51GD2268",
      "DL1PD5431",
      "DL1PD5884",
      "DL51EV9987",
      "DL51EV3046",
      "DL51EV3737",
      "DL1PD8932",
      "DL51EV2505",
      "DL1PD8709",
      "DL1PD6943",
      "DL51GD3318",
      "DL1PD6015",
      "DL51EV0830",
      "DL1PD8774",
      "DL51GD9161"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL1PD5446",
      "DL1PD5699",
      "DL1PD7391",
      "DL1PD5832",
      "DL1PD5886",
      "DL1PD6019",
      "DL1PD4746",
      "DL1PD5499",
      "DL51GD9003",
      "DL1PD5553",
      "DL1PD4275",
      "DL51EV0298",
      "DL51EV0851",
      "DL1PD5621",
      "DL51GD3260"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL1PD5821",
      "DL1PD9640",
      "DL51GD2239",
      "DL51EV4022",
      "DL1PD4306",
      "DL1PD5514",
      "DL51EV3781",
      "DL1PD5837",
      "DL1PD5838",
      "DL1PD4984",
      "DL1PD5985",
      "DL1PD8364",
      "DL51GD9075",
      "DL1PD8764",
      "DL1PD8319"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL1PD8333",
      "DL1PD4251",
      "DL1PD5698",
      "DL51EV0451",
      "DL1PE0117",
      "DL1PD8241",
      "DL1PD4237",
      "DL1PD5913",
      "DL1PD8739",
      "DL1PD8902",
      "DL1PD6025",
      "DL51GD9042",
      "DL1PD6046",
      "DL1PD4856",
      "DL1PD5452"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL1PD8817",
      "DL1PD7354",
      "DL1PD4248",
      "DL1PD6125",
      "DL51GD2906",
      "DL1PD8326",
      "DL1PD8855",
      "DL51GD8917",
      "DL1PD5995",
      "DL1PD8369",
      "DL1PD5997",
      "DL51GD2554",
      "DL1PD5614",
      "DL1PD6110",
      "DL51EV3193"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL51GD9056",
      "DL51GD8597",
      "DL1PD8831",
      "DL1PD8271",
      "DL1PD7811",
      "DL1PD8455",
      "DL1PD9906",
      "DL1PD4950",
      "DL1PD8922",
      "DL51GD9025",
      "DL51GD9081",
      "DL51GD8911",
      "DL1PD5088",
      "DL1PD6065",
      "DL51EV3152"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL1PD8357",
      "DL1PD6053",
      "DL1PD5892",
      "DL1PD8226",
      "DL51EV0438",
      "DL1PD6116",
      "DL1PD8210",
      "DL1PD5943",
      "DL1PD4612",
      "DL1PD9902",
      "DL1PD8353",
      "DL51GD4232",
      "DL1PD5573",
      "DL51EV0909",
      "DL1PD6113"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL1PD6428",
      "DL1PD5236",
      "DL1PE0154",
      "DL1PD5640",
      "DL51GD2694",
      "DL51GD8969",
      "DL51EV3730",
      "DL51EV3796",
      "DL1PD6453",
      "DL1PD6442",
      "DL1PD5022",
      "DL1PD8815",
      "DL51GD2984",
      "DL1PD6028",
      "DL1PD8443"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL1PD5975",
      "DL1PD5183",
      "DL51GD9554",
      "DL1PD6011",
      "DL51EV0895",
      "DL1PE0146",
      "DL51GD8525",
      "DL1PD4687",
      "DL1PD8877",
      "DL1PD5686",
      "DL1PD4760",
      "DL51GD9049",
      "DL1PD9259",
      "DL1PD9919",
      "DL1PD8324"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL1PD8366",
      "DL51GD2249",
      "DL1PD5263",
      "DL1PD6117",
      "DL1PD6378",
      "DL1PD8240",
      "DL1PD5896",
      "DL1PD5129",
      "DL1PD7514",
      "DL51GD9757",
      "DL1PD8915",
      "DL1PD5780",
      "DL1PD5184",
      "DL1PD4968",
      "DL1PD5302"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL1PD5272",
      "DL51EV8687",
      "DL51EV3708",
      "DL1PD5406",
      "DL1PD5670",
      "DL51EV3115",
      "DL51GD9088",
      "DL1PD8185",
      "DL1PD7448",
      "DL1PD5204",
      "DL51EV3154",
      "DL1PD8581",
      "DL1PD8828",
      "DL1PD8849",
      "DL1PD4674"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL51GD2289",
      "DL1PD4277",
      "DL1PD5389",
      "DL51EV0212",
      "DL1PD4603",
      "DL51GD2631",
      "DL1PD8703",
      "DL51EV3172",
      "DL51EV3850",
      "DL51EV0408",
      "DL1PD5757",
      "DL1PD6068",
      "DL51GD2243",
      "DL1PD5604",
      "DL51GD2910"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL51GD3924",
      "DL1PD4993",
      "DL51GD8686",
      "DL1PD5034",
      "DL51GD8909",
      "DL1PD7482",
      "DL1PD6035",
      "DL1PD8053",
      "DL1PD6063",
      "DL1PE0276",
      "DL1PD8783",
      "DL1PD4648",
      "DL1PD5880",
      "DL51GD9284",
      "DL1PD7915"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL1PD9914",
      "DL1PD8252",
      "DL51EV3800",
      "DL51GD3991",
      "DL1PD8481",
      "DL1PD8347",
      "DL1PD6030",
      "DL1PD7542",
      "DL51GD8681",
      "DL1PD5144",
      "DL1PD8732",
      "DL51GD8963",
      "DL51EV3157",
      "DL1PD8337",
      "DL51GD9610"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL51GD9055",
      "DL1PD8359",
      "DL51GD8903",
      "DL1PD4882",
      "DL1PD6157",
      "DL1PD9984",
      "DL1PD6862",
      "DL51GD8948",
      "DL51GD9021",
      "DL51EV3741",
      "DL1PD5711",
      "DL1PD9058",
      "DL1PD6358",
      "DL1PD5496",
      "DL1PD9530"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL51EV0897",
      "DL1PD4697",
      "DL1PD6142",
      "DL1PD7534",
      "DL1PD6043",
      "DL1PD9625",
      "DL51EV3168",
      "DL51GD2610",
      "DL1PD8279",
      "DL1PD5908",
      "DL51GD2966",
      "DL51EV3723",
      "DL1PD5151",
      "DL1PD5712",
      "DL1PD8936"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL1PD6128",
      "DL51EV2030",
      "DL51EV3739",
      "DL1PD8197",
      "DL51GD2315",
      "DL1PD6422",
      "DL51EV0631",
      "DL1PD5940",
      "DL1PD9778",
      "DL51GD9007",
      "DL51GD2224",
      "DL1PD4256",
      "DL51EV9885",
      "DL1PD4716",
      "DL1PD4919"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL1PD8401",
      "DL51GD3349",
      "DL1PD5247",
      "DL1PD6060",
      "DL1PD5979",
      "DL1PD6050",
      "DL1PD6219",
      "DL1PD8458",
      "DL1PD4816",
      "DL1PD5432",
      "DL51GD9059",
      "DL51EV0184",
      "DL51GD9074",
      "DL1PD6071",
      "DL1PD4855"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL1PD5140",
      "DL1PD6069",
      "DL51GD2219",
      "DL1PD5154",
      "DL1PD4608",
      "DL51EV1717",
      "DL1PD5415",
      "DL1PD5025",
      "DL51EV0231",
      "DL1PD4186",
      "DL1PD8251",
      "DL51GD3345",
      "DL1PD8125",
      "DL1PD7536",
      "DL1PD6003"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL51GD9060",
      "DL1PD5349",
      "DL51EV8669",
      "DL51EV1779",
      "DL1PD8270",
      "DL1PD5938",
      "DL1PD8217",
      "DL1PD6002",
      "DL1PD5338",
      "DL1PD8363",
      "DL51GD8417",
      "DL1PD5942",
      "DL51GD9062",
      "DL1PD4839",
      "DL1PD5882"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL1PD7622",
      "DL1PD8826",
      "DL1PD6452",
      "DL1PD6134",
      "DL1PD8285",
      "DL51GD9726",
      "DL51GD8955",
      "DL1PD9898",
      "DL1PD8821",
      "DL1PD7517",
      "DL1PD8284",
      "DL1PD8360",
      "DL1PD4989",
      "DL1PD4847",
      "DL1PD9554"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL1PD6017",
      "DL1PD4346",
      "DL51GD9099",
      "DL51GD3959",
      "DL1PD6108",
      "DL1PD8189",
      "DL1PD5836",
      "DL1PD9486",
      "DL1PD8390",
      "DL51GD9040",
      "DL1PD5161",
      "DL51GD8994",
      "DL1PD8331",
      "DL51EV3034",
      "DL51GD9089"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL1PD4561",
      "DL1PD8950",
      "DL51EV0203",
      "DL1PD5289",
      "DL51EV0520",
      "DL1PD8198",
      "DL1PD8235",
      "DL1PD6137",
      "DL51GD2547",
      "DL1PD9948",
      "DL1PD8445",
      "DL1PD5461",
      "DL51EV3343",
      "DL1PD5012",
      "DL51GD9696"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL1PD6101",
      "DL51EV2515",
      "DL51GD3756",
      "DL1PD5333",
      "DL1PD5398",
      "DL1PD5470",
      "DL1PD6037",
      "DL1PD8236",
      "DL51GD9029",
      "DL51GD3106",
      "DL1PD8202",
      "DL1PD5428",
      "DL1PD5242",
      "DL1PD5462",
      "DL51EV3516"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL1PD4377",
      "DL1PD8085",
      "DL51GD9672",
      "DL1PD4594",
      "DL1PD8884",
      "DL1PD8329",
      "DL51GD9519",
      "DL1PD5336",
      "DL1PD5091",
      "DL1PD6127",
      "DL1PD5909",
      "DL51EV3062",
      "DL51GD9529",
      "DL1PD6010",
      "DL1PD6107"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL1PD9960",
      "DL1PD9545",
      "DL51GD4229",
      "DL1PD4591",
      "DL1PD5056",
      "DL1PD6154",
      "DL51GD2857",
      "DL51GD9033",
      "DL1PD4630",
      "DL1PD8309",
      "DL51EV3553",
      "DL1PD5810",
      "DL1PD4661",
      "DL1PD6377",
      "DL51GD9079"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL1PD8839",
      "DL1PD5137",
      "DL51GD8993",
      "DL1PD4085",
      "DL1PD4330",
      "DL51EV2009",
      "DL51EV3245",
      "DL1PD4799",
      "DL1PD8257",
      "DL1PD8342",
      "DL51GD9096",
      "DL1PD4872",
      "DL51GD2246",
      "DL51GD8924",
      "DL1PD5135"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL1PD5583",
      "DL51GD9014",
      "DL51EV3537",
      "DL1PD5327",
      "DL1PD4463",
      "DL51EV1729",
      "DL1PD5244",
      "DL1PD6021",
      "DL1PD9384",
      "DL1PD5083",
      "DL1PD7866",
      "DL51GD9031",
      "DL51GD8919",
      "DL1PD8796",
      "DL1PD5450"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL51GD8568",
      "DL51GD9094",
      "DL51EV3133",
      "DL1PD8761",
      "DL51GD8972",
      "DL1PD8740",
      "DL51EV3138",
      "DL1PD8328",
      "DL1PD8413",
      "DL1PD4565",
      "DL1PD7498",
      "DL1PD6067",
      "DL51GD8768",
      "DL1PD6051",
      "DL1PD7934"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL1PD5819",
      "DL1PD5376",
      "DL1PD6006",
      "DL51GD8784",
      "DL51EV3123",
      "DL1PD8835",
      "DL1PD7987",
      "DL1PD7564",
      "DL1PD6351",
      "DL1PD4197",
      "DL1PD8426",
      "DL1PD6759",
      "DL1PD8289",
      "DL1PD4891",
      "DL51EV3766"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL1PD5831",
      "DL1PD8216",
      "DL51EV1564",
      "DL51GD8942",
      "DL51GD9068",
      "DL51GD2148",
      "DL1PD4811",
      "DL1PD6135",
      "DL51GD9002",
      "DL51EV3551",
      "DL51EV1748",
      "DL1PD4129",
      "DL51EV3128",
      "DL1PD8797",
      "DL51EV0143"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL51GD9013",
      "DL1PD4633",
      "DL51EV3196",
      "DL51GD2534",
      "DL51GD2908",
      "DL51GD9084",
      "DL1PD5395",
      "DL1PD5178",
      "DL1PD5944",
      "DL1PD8296",
      "DL1PD5910",
      "DL51GD2890",
      "DL1PD6126",
      "DL51EV3209",
      "DL1PD6269"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL51GD8457",
      "DL1PD8874",
      "DL1PD8466",
      "DL1PD9868",
      "DL1PD8829",
      "DL1PD5488",
      "DL1PD7546",
      "DL1PD5607",
      "DL1PD8335",
      "DL1PD5895",
      "DL51GD2979",
      "DL51EV9766",
      "DL1PD6089",
      "DL1PD4742",
      "DL1PD5962"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL1PD5286",
      "DL1PD5167",
      "DL1PD7650",
      "DL51EV1784",
      "DL1PD6270",
      "DL1PD8459",
      "DL1PD6041",
      "DL1PD5929",
      "DL1PD8982",
      "DL1PD5132",
      "DL1PD6091",
      "DL51GD2662",
      "DL51EV3126",
      "DL1PD5912",
      "DL1PD4913"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL1PD6173",
      "DL1PD5864",
      "DL1PD6393",
      "DL1PD9912",
      "DL51GD9044",
      "DL1PD6008",
      "DL51EV1519",
      "DL51EV8675",
      "DL1PD6070",
      "DL51GD2278",
      "DL1PD5361",
      "DL1PD6136",
      "DL51GD3170",
      "DL1PD5881",
      "DL51GD3397"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL1PD5190",
      "DL1PD8388",
      "DL1PD8287",
      "DL1PD8694",
      "DL1PD8820",
      "DL1PD6368",
      "DL1PD5952",
      "DL51EV3543",
      "DL51GD9017",
      "DL1PD5911",
      "DL51GD2215",
      "DL1PD6005",
      "DL51GD8995",
      "DL51EV2583",
      "DL1PD5920"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL1PD8809",
      "DL1PD5536",
      "DL1PD5924",
      "DL1PD5931",
      "DL51GD2299",
      "DL1PE0691",
      "DL1PD6042",
      "DL51GD2276",
      "DL1PD5445",
      "DL1PD5373",
      "DL1PD7361",
      "DL1PD4489",
      "DL1PE0692",
      "DL1PD5883",
      "DL1PD5930"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL1PD5284",
      "DL51GD8467",
      "DL1PD5941",
      "DL1PD4494",
      "DL51GD2942",
      "DL51GD2692",
      "DL1PD7570",
      "DL1PD5955",
      "DL1PD7999",
      "DL1PD5904",
      "DL1PD4997",
      "DL1PD6801",
      "DL1PD8367",
      "DL1PD8562",
      "DL1PD8321"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL51GD8933",
      "DL1PD8560",
      "DL1PD5625",
      "DL1PD5959",
      "DL1PD5276",
      "DL1PD8468",
      "DL1PD4926",
      "DL1PD7247",
      "DL51GD2790",
      "DL1PD7399",
      "DL1PE0188",
      "DL51GD2623",
      "DL1PD8380",
      "DL1PD7015",
      "DL51EV1680"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL51GD2862",
      "DL51EV3191",
      "DL51GD2313",
      "DL1PD8598",
      "DL51EV3721",
      "DL51GD2566",
      "DL1PD9924",
      "DL1PD5914",
      "DL1PD7251",
      "DL51GD2038",
      "DL1PE0296",
      "DL1PD5667",
      "DL1PD6870",
      "DL51EV3158",
      "DL1PD4800"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL1PD4605",
      "DL1PD4588",
      "DL51GD2205",
      "DL1PD5245",
      "DL1PD8218",
      "DL1PD6683",
      "DL51EV1741",
      "DL51GD2638",
      "DL51EV3736",
      "DL1PD8323",
      "DL1PD5673",
      "DL51GD2310",
      "DL1PD8744",
      "DL1PD5253",
      "DL51GD8692"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL1PD8334",
      "DL1PD5391",
      "DL1PE0476",
      "DL1PD4598",
      "DL51EV3136",
      "DL1PD8243",
      "DL1PD4665",
      "DL1PD8352",
      "DL1PD6166",
      "DL51GD2365",
      "DL1PD9941",
      "DL1PD8885",
      "DL1PD8315",
      "DL1PD8280",
      "DL1PD6417"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL1PD8845",
      "DL1PD5234",
      "DL51EV0491",
      "DL51GD8600",
      "DL51EV3677",
      "DL1PD8946",
      "DL51GD8781",
      "DL51EV0674",
      "DL1PD7226",
      "DL51EV3013",
      "DL1PD6846",
      "DL1PD8302",
      "DL51EV3122",
      "DL1PD5696",
      "DL1PE0185"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL1PD5682",
      "DL1PD6168",
      "DL51EV3950",
      "DL1PD9927",
      "DL51GD9047",
      "DL1PD8974",
      "DL1PD9742",
      "DL51EV2060",
      "DL1PD8213",
      "DL51EV0123",
      "DL51GD2218",
      "DL51GD8922",
      "DL51GD8698",
      "DL1PD4317",
      "DL51EV8685"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL1PD8306",
      "DL1PD7552",
      "DL1PE0661",
      "DL1PD8146",
      "DL1PD8919",
      "DL51EV1755",
      "DL1PD8258",
      "DL1PD8846",
      "DL1PD5888",
      "DL51GD8405",
      "DL51EV0447",
      "DL51GD2951",
      "DL1PD8428",
      "DL51GD8945",
      "DL1PD5343"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL1PD8447",
      "DL1PD9938",
      "DL1PD8775",
      "DL1PD8854",
      "DL51EV4051",
      "DL1PD7484",
      "DL1PD5833",
      "DL1PE0129",
      "DL51GD3105",
      "DL1PD5437",
      "DL1PD9666",
      "DL1PD8355",
      "DL1PD8060",
      "DL1PD6844",
      "DL51GD2937"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL51EV2544",
      "DL1PD4659",
      "DL1PD8190",
      "DL51GD9624",
      "DL1PD5005",
      "DL1PD7885",
      "DL1PD5313",
      "DL1PD8384",
      "DL51GD9093",
      "DL1PD5739",
      "DL1PD8233",
      "DL1PD4859",
      "DL1PD7936",
      "DL1PD4131",
      "DL1PD9909"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL1PD5639",
      "DL51EV3728",
      "DL51EV3701",
      "DL51EV2525",
      "DL1PD4676",
      "DL1PD7908",
      "DL51EV3131",
      "DL1PD5074",
      "DL1PD8906",
      "DL1PD8578",
      "DL1PD8892",
      "DL51GD2216",
      "DL1PD8300",
      "DL51EV1897",
      "DL1PD7929"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL51GD2599",
      "DL51EV3785",
      "DL1PD8229",
      "DL1PD9524",
      "DL51GD2283",
      "DL51GD3186",
      "DL1PD7942",
      "DL51GD2248",
      "DL1PD5104",
      "DL1PD5956",
      "DL1PD5774",
      "DL1PD4119",
      "DL51EV1439",
      "DL1PD8935",
      "DL1PD7926"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL1PD4867",
      "DL1PD9727",
      "DL51EV1762",
      "DL1PD4429",
      "DL1PD5951",
      "DL1PD7920",
      "DL1PD7487",
      "DL51GD8543",
      "DL1PD8288",
      "DL1PD8212",
      "DL51GD2550",
      "DL1PD5164",
      "DL51GD2604",
      "DL51EV0821",
      "DL51EV3718"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL1PD5218",
      "DL1PD7950",
      "DL51GD8538",
      "DL1PD8291",
      "DL1PE0635",
      "DL1PD5601",
      "DL1PD8448",
      "DL1PD8313",
      "DL1PD8375",
      "DL51EV3170",
      "DL51EV2531",
      "DL1PD8450",
      "DL51EV8697",
      "DL1PD5067",
      "DL1PD7556"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL51GD2860",
      "DL1PD7538",
      "DL1PD8318",
      "DL1PD9576",
      "DL1PD9883",
      "DL51GD2342",
      "DL51GD3182",
      "DL51GD9699",
      "DL1PD9130",
      "DL51GD9092",
      "DL1PD5871",
      "DL51EV2571",
      "DL51GD2568",
      "DL51GD2975",
      "DL1PD9523"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL1PD8857",
      "DL1PD4166",
      "DL1PD5466",
      "DL51EV3284",
      "DL1PD4973",
      "DL1PD8843",
      "DL51EV2018",
      "DL51GD3300",
      "DL51EV3250",
      "DL1PD5325",
      "DL51GD9206",
      "DL1PD8421",
      "DL1PD6004",
      "DL51GD2533",
      "DL1PD6020"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL1PD7557",
      "DL1PD5689",
      "DL51GD9053",
      "DL1PD4227",
      "DL1PD5889",
      "DL51EV1774",
      "DL51EV1751",
      "DL1PD5916",
      "DL51EV3166",
      "DL1PD8891",
      "DL1PD8392",
      "DL1PD4582",
      "DL51GD3178",
      "DL1PD5617",
      "DL1PD5899"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL1PD7535",
      "DL1PD8989",
      "DL1PD6097",
      "DL51EV3226",
      "DL51GD4036",
      "DL1PD8777",
      "DL1PD7530",
      "DL1PD8273",
      "DL51EV9781",
      "DL51GD2690",
      "DL51GD3254",
      "DL51GD2964",
      "DL51EV1793",
      "DL51GD2584",
      "DL51GD2518"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL1PD8255",
      "DL1PD5702",
      "DL51GD2202",
      "DL1PD9093",
      "DL51GD2789",
      "DL1PD8397",
      "DL51GD2653",
      "DL1PD5203",
      "DL1PD8847",
      "DL1PD4485",
      "DL1PD8864",
      "DL1PD5235",
      "DL1PD8840",
      "DL1PD5658",
      "DL1PD5342"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL51GD2260",
      "DL1PD8833",
      "DL51GD2358",
      "DL51GD2255",
      "DL1PD5648",
      "DL51GD2389",
      "DL1PD4982",
      "DL1PD5735",
      "DL1PD7617",
      "DL1PD8267",
      "DL1PD7547",
      "DL1PD8351",
      "DL1PD6085",
      "DL1PD5906",
      "DL1PD5643"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL51GD2507",
      "DL1PD7563",
      "DL1PD8051",
      "DL1PD4467",
      "DL51GD2230",
      "DL1PD5110",
      "DL1PD4521",
      "DL1PD6835",
      "DL1PD5976",
      "DL1PD8705",
      "DL1PD6174",
      "DL1PD5950",
      "DL1PD5897",
      "DL1PD5922",
      "DL1PD7173"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL1PD8045",
      "DL51EV9800",
      "DL51EV1069",
      "DL51GD8531",
      "DL51GD8700",
      "DL1PD6695",
      "DL51EV0861",
      "DL51GD8726",
      "DL1PD6738",
      "DL51EV0957",
      "DL51GD8795",
      "DL51EV0952",
      "DL51EV9875",
      "DL51EV1061",
      "DL1PD4652"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL51GD3303",
      "DL51GD8956",
      "DL1PD6681",
      "DL1PD5186",
      "DL1PD5907",
      "DL1PD4706",
      "DL1PD4355",
      "DL1PD4737",
      "DL1PD4712",
      "DL1PD4369",
      "DL1PD4183",
      "DL1PD4600",
      "DL1PD4320",
      "DL1PD4570",
      "DL1PD4672"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL1PD4510",
      "DL1PD5314",
      "DL1PD4788",
      "DL1PD4750",
      "DL1PD4793",
      "DL1PD4747",
      "DL1PD4965",
      "DL1PD4581",
      "DL1PD4453",
      "DL1PD4506",
      "DL1PD4321",
      "DL1PD5386",
      "DL1PD4352",
      "DL1PD4325",
      "DL1PD4315"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL1PD4371",
      "DL1PD4711",
      "DL1PD4776",
      "DL1PD5347",
      "DL1PD4284",
      "DL1PD4194",
      "DL1PD4602",
      "DL1PD4749",
      "DL1PD4344",
      "DL1PD9536",
      "DL1PD9519",
      "DL1PD5281",
      "DL1PD5340",
      "DL1PD4929",
      "DL1PD4728"
    ]
  },
  {
    "operation_date": "2026-11-21",
    "vehicle_list": [
      "DL1PD4245"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL1PD4960",
      "DL1PD4844",
      "DL1PD4884",
      "DL1PD4733",
      "DL51EV0203",
      "DL1PD9674",
      "DL1PD4778",
      "DL51GD4061",
      "DL51GD2303",
      "DL51GD9659",
      "DL51GD2240",
      "DL51GD2321",
      "DL1PD5992",
      "DL1PD9919",
      "DL51GD2851"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL51GD2218",
      "DL1PD5984",
      "DL51GD9576",
      "DL1PD8760",
      "DL1PD5681",
      "DL51GD3221",
      "DL1PD7015",
      "DL1PD5704",
      "DL1PD8947",
      "DL51GD9596",
      "DL51EV1548",
      "DL1PD8958",
      "DL1PD8973",
      "DL1PD5485",
      "DL1PD4188"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL51EV0447",
      "DL51EV3790",
      "DL51EV0851",
      "DL1PD8805",
      "DL51EV1536",
      "DL1PD5761",
      "DL1PD6016",
      "DL1PD7214",
      "DL51GD9799",
      "DL1PD8915",
      "DL51GD2604",
      "DL1PD4851",
      "DL1PD8554",
      "DL51GD9663",
      "DL1PD8357"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL1PD5907",
      "DL1PD5124",
      "DL1PD8344",
      "DL1PD6351",
      "DL51GD2285",
      "DL1PD8209",
      "DL1PD5221",
      "DL1PD4986",
      "DL51EV3592",
      "DL1PD5076",
      "DL51GD9519",
      "DL51GD2230",
      "DL51GD2546",
      "DL1PD4842",
      "DL51GD9678"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL51GD9088",
      "DL51EV3171",
      "DL1PD5431",
      "DL1PE0213",
      "DL1PD5581",
      "DL51EV0830",
      "DL51EV3723",
      "DL1PD9698",
      "DL1PD4856",
      "DL1PD7199",
      "DL51GD8935",
      "DL51GD3132",
      "DL1PD8751",
      "DL1PD4803",
      "DL1PD8972"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL1PD5553",
      "DL51EV3546",
      "DL1PD8784",
      "DL1PD4565",
      "DL51EV9724",
      "DL1PD5644",
      "DL1PD5126",
      "DL1PD6943",
      "DL1PD8909",
      "DL1PD8313",
      "DL1PD4306",
      "DL1PD6428",
      "DL1PD7558",
      "DL51GD3300",
      "DL1PD5621"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL1PD8283",
      "DL1PD8439",
      "DL51EV3136",
      "DL1PD5499",
      "DL1PD5468",
      "DL51EV3555",
      "DL1PD5737",
      "DL1PD8319",
      "DL51GD9615",
      "DL51GD2518",
      "DL1PD8821",
      "DL1PD5999",
      "DL1PD8703",
      "DL51GD4210",
      "DL1PD4280"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL51EV0816",
      "DL1PD5699",
      "DL1PD5514",
      "DL51GD2554",
      "DL1PD8378",
      "DL1PD5157",
      "DL1PD5985",
      "DL1PD5452",
      "DL1PD6015",
      "DL51GD2239",
      "DL1PD5946",
      "DL51GD9161",
      "DL1PD4580",
      "DL51EV0298",
      "DL1PD8226"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL1PD5892",
      "DL51GD9610",
      "DL1PD8777",
      "DL1PD8333",
      "DL1PD8182",
      "DL1PD5614",
      "DL51GD9060",
      "DL1PD8883",
      "DL1PD5997",
      "DL51GD9074",
      "DL1PD8952",
      "DL1PD6379",
      "DL51EV2505",
      "DL1PD7354",
      "DL1PD4251"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL1PD6110",
      "DL1PD4984",
      "DL1PD4631",
      "DL1PD6044",
      "DL1PD5936",
      "DL1PD4612",
      "DL1PD5446",
      "DL1PD8743",
      "DL51GD9081",
      "DL51EV3154",
      "DL51GD8576",
      "DL51GD9057",
      "DL1PD8831",
      "DL1PD7811",
      "DL1PD6064"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL1PD4248",
      "DL1PD5190",
      "DL51GD4232",
      "DL1PE0163",
      "DL1PD4832",
      "DL51EV0491",
      "DL1PD8358",
      "DL1PD6053",
      "DL1PD6019",
      "DL51GD2258",
      "DL1PD4321",
      "DL1PD8922",
      "DL1PD8363",
      "DL51EV3014",
      "DL51GD2876"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL1PD8270",
      "DL1PD5799",
      "DL51EV3721",
      "DL1PD9967",
      "DL51GD8523",
      "DL1PD6442",
      "DL51EV1607",
      "DL1PD7226",
      "DL51EV3750",
      "DL1PD6125",
      "DL51GD2694",
      "DL1PD8369",
      "DL1PD9904",
      "DL1PD5640",
      "DL1PD5088"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL51GD9094",
      "DL51EV3741",
      "DL51GD8969",
      "DL51EV3108",
      "DL1PD6116",
      "DL51GD2984",
      "DL51EV0408",
      "DL1PD8279",
      "DL1PD5314",
      "DL1PD7578",
      "DL1PD7192",
      "DL51EV0231",
      "DL1PD5302",
      "DL51GD8919",
      "DL51GD8525"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL1PD8259",
      "DL1PD6395",
      "DL1PD4674",
      "DL1PD8535",
      "DL51GD9757",
      "DL1PD8323",
      "DL1PD8235",
      "DL51GD8710",
      "DL1PD5333",
      "DL1PD5183",
      "DL1PD5348",
      "DL1PE0129",
      "DL1PD6011",
      "DL1PD8371",
      "DL51GD9529"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL1PD8809",
      "DL1PD6199",
      "DL1PD5975",
      "DL51GD9565",
      "DL51EV9087",
      "DL1PD8392",
      "DL1PD8189",
      "DL1PD4705",
      "DL1PD4510",
      "DL1PD4788",
      "DL1PD8470",
      "DL1PE0117",
      "DL51GD9672",
      "DL1PD4760",
      "DL1PD5880"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL1PD8817",
      "DL1PD5896",
      "DL1PD8243",
      "DL1PD4369",
      "DL1PE0566",
      "DL1PD4277",
      "DL1PD6174",
      "DL51GD9097",
      "DL1PD5670",
      "DL1PD5129",
      "DL1PD8939",
      "DL1PD5686",
      "DL1PD7196",
      "DL51GD9017",
      "DL1PD5573"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL1PD6117",
      "DL1PD5831",
      "DL1PD5757",
      "DL51GD2289",
      "DL51EV3533",
      "DL1PD5204",
      "DL1PD6043",
      "DL1PD8828",
      "DL1PD5403",
      "DL1PD5406",
      "DL1PD6855",
      "DL1PD5711",
      "DL51GD9031",
      "DL1PD6046",
      "DL1PD9455"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL51EV2560",
      "DL1PD7545",
      "DL1PD7622",
      "DL1PD8343",
      "DL1PD8815",
      "DL1PD8799",
      "DL1PD8079",
      "DL1PD7915",
      "DL1PD8349",
      "DL1PD8936",
      "DL1PE0102",
      "DL51GD3372",
      "DL51GD9062",
      "DL1PD6048",
      "DL1PD9960"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL51GD4293",
      "DL1PD8207",
      "DL51GD3959",
      "DL1PD9778",
      "DL51EV0895",
      "DL1PD4712",
      "DL1PD6157",
      "DL1PD8361",
      "DL51GD8681",
      "DL51GD2261",
      "DL51EV0829",
      "DL1PD4882",
      "DL51GD2282",
      "DL51GD2254",
      "DL51GD2910"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL51EV1622",
      "DL1PD9613",
      "DL1PD5432",
      "DL51EV3910",
      "DL1PD4855",
      "DL1PD8247",
      "DL1PD6136",
      "DL1PD9937",
      "DL1PD4716",
      "DL1PD5886",
      "DL51GD8686",
      "DL1PD5857",
      "DL1PD6219",
      "DL1PD5325",
      "DL1PD5960"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL1PD4919",
      "DL1PD8942",
      "DL51GD2363",
      "DL1PD5151",
      "DL1PD5386",
      "DL51GD2966",
      "DL1PD8290",
      "DL1PD8533",
      "DL1PD8732",
      "DL1PD4256",
      "DL1PD4706",
      "DL1PD7526",
      "DL51GD9284",
      "DL51EV2531",
      "DL1PD5712"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL1PD4965",
      "DL51GD9063",
      "DL1PD4608",
      "DL51GD8911",
      "DL51GD9014",
      "DL1PD9892",
      "DL1PD4615",
      "DL1PD5496",
      "DL1PD4697",
      "DL51GD9096",
      "DL1PD8807",
      "DL1PD4816",
      "DL1PD8906",
      "DL1PD6128",
      "DL1PD4506"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL1PD6069",
      "DL51GD8903",
      "DL51EV2585",
      "DL1PD6393",
      "DL51EV4051",
      "DL51EV2066",
      "DL1PD4186",
      "DL1PD4648",
      "DL51EV3175",
      "DL1PD4561",
      "DL1PD6067",
      "DL51GD8417",
      "DL1PD7542",
      "DL51GD2635",
      "DL1PD5147"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL1PD6017",
      "DL1PD5330",
      "DL1PD6003",
      "DL1PD4509",
      "DL1PD5140",
      "DL1PD8884",
      "DL1PD6034",
      "DL51GD9013",
      "DL1PD8356",
      "DL1PD6006",
      "DL51EV3551",
      "DL1PD8839",
      "DL51GD9089",
      "DL1PD7981",
      "DL1PD4747"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL51GD3134",
      "DL1PD8302",
      "DL51EV3780",
      "DL1PD8210",
      "DL1PD4284",
      "DL1PD4839",
      "DL1PD6137",
      "DL1PD8321",
      "DL51GD9084",
      "DL1PD5154",
      "DL1PD6002",
      "DL51EV3537",
      "DL1PD8711",
      "DL1PD4194",
      "DL1PD4687"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL1PD7926",
      "DL1PD5942",
      "DL1PD5893",
      "DL1PD7563",
      "DL51GD2825",
      "DL1PD9729",
      "DL1PD5836",
      "DL1PD5012",
      "DL1PD8215",
      "DL1PD8280",
      "DL51GD9025",
      "DL1PD8231",
      "DL1PD6134",
      "DL51EV3034",
      "DL51EV2515"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL51GD8698",
      "DL1PD8443",
      "DL51GD9696",
      "DL51GD2279",
      "DL1PD8353",
      "DL1PD4847",
      "DL1PD8284",
      "DL1PD5247",
      "DL1PD6452",
      "DL51GD8948",
      "DL1PD4602",
      "DL1PD8445",
      "DL1PD5338",
      "DL51EV0884",
      "DL51EV1718"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL1PD5161",
      "DL1PD9742",
      "DL1PD8156",
      "DL1PD4989",
      "DL51GD9077",
      "DL1PD4969",
      "DL1PD6050",
      "DL1PD8837",
      "DL1PD4367",
      "DL1PD8299",
      "DL51GD9059",
      "DL1PD6127",
      "DL1PD5461",
      "DL51GD9021",
      "DL1PD5322"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL1PD4346",
      "DL1PD9656",
      "DL51GD2642",
      "DL51GD9007",
      "DL1PD5963",
      "DL51EV3190",
      "DL1PD5470",
      "DL1PD4353",
      "DL51GD8972",
      "DL1PD8292",
      "DL51EV3541",
      "DL1PD5462",
      "DL51EV2574",
      "DL1PD8442",
      "DL1PD9569"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL1PD5649",
      "DL1PD5343",
      "DL1PD6377",
      "DL1PD8310",
      "DL51EV0520",
      "DL1PD8563",
      "DL51GD2507",
      "DL1PD4594",
      "DL1PD8774",
      "DL1PD4591",
      "DL51GD3500",
      "DL1PD5329",
      "DL51GD8784",
      "DL1PD7498",
      "DL51GD9009"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL1PE0691",
      "DL1PD5428",
      "DL51GD2315",
      "DL51GD9079",
      "DL1PD5940",
      "DL51EV1865",
      "DL1PD7530",
      "DL51GD4032",
      "DL1PD8459",
      "DL1PD5118",
      "DL51GD9033",
      "DL51EV3553",
      "DL1PD8375",
      "DL1PD9922",
      "DL51EV3618"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL1PD4793",
      "DL51EV3196",
      "DL51GD8747",
      "DL1PD8030",
      "DL51GD9053",
      "DL51GD3747",
      "DL1PD9505",
      "DL51GD2964",
      "DL51EV3062",
      "DL1PD6108",
      "DL1PD5643",
      "DL51GD8924",
      "DL1PD6100",
      "DL51GD8963",
      "DL1PD4769"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL1PD8136",
      "DL51EV1244",
      "DL1PD5132",
      "DL1PD4661",
      "DL51GD8993",
      "DL1PD4950",
      "DL1PD4453",
      "DL1PD5474",
      "DL1PD5696",
      "DL51EV3245",
      "DL1PD9924",
      "DL1PD6123",
      "DL51GD8512",
      "DL51EV0897",
      "DL1PD8241"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL1PD4638",
      "DL1PD8935",
      "DL51EV0438",
      "DL51GD9055",
      "DL51GD8568",
      "DL1PD4630",
      "DL1PD8468",
      "DL51EV3746",
      "DL1PD8896",
      "DL1PD9109",
      "DL1PD8413",
      "DL1PD4685",
      "DL51GD8936",
      "DL1PD4085",
      "DL1PD8628"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL1PD4723",
      "DL1PD7918",
      "DL51EV0821",
      "DL51EV3266",
      "DL1PD5137",
      "DL51GD9056",
      "DL1PD9093",
      "DL51EV1748",
      "DL1PD4463",
      "DL1PD5872",
      "DL51GD9075",
      "DL1PD5281",
      "DL1PD4330",
      "DL51GD2228",
      "DL51EV0451"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL1PD8342",
      "DL51GD2908",
      "DL1PD6778",
      "DL1PD6126",
      "DL1PD4872",
      "DL1PD6021",
      "DL51GD1496",
      "DL1PD7924",
      "DL1PD6037",
      "DL51GD8974",
      "DL1PD6269",
      "DL1PD6063",
      "DL1PD6038",
      "DL1PD8337",
      "DL1PD4811"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL51GD9099",
      "DL51EV3677",
      "DL51GD9092",
      "DL51EV1733",
      "DL1PD9533",
      "DL1PD5601",
      "DL51EV2586",
      "DL1PD4129",
      "DL51EV1519",
      "DL1PD5944",
      "DL51GD9042",
      "DL1PD5417",
      "DL1PD8903",
      "DL51GD9002",
      "DL51GD2385"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL1PD4891",
      "DL1PD5932",
      "DL1PD5178",
      "DL1PD4948",
      "DL51GD9068",
      "DL51GD2250",
      "DL51GD2235",
      "DL51EV1665",
      "DL1PD7484",
      "DL1PD8544",
      "DL1PD4633",
      "DL1PD4197",
      "DL1PD5821",
      "DL1PD4742",
      "DL51EV0212"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL1PD7650",
      "DL1PD8908",
      "DL1PD5488",
      "DL1PD5395",
      "DL1PD5475",
      "DL1PD5962",
      "DL51EV1729",
      "DL51EV3209",
      "DL1PD6135",
      "DL1PD4600",
      "DL1PD7361",
      "DL1PD4315",
      "DL51GD2631",
      "DL51EV1825",
      "DL51EV1446"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL1PD5376",
      "DL1PD6270",
      "DL1PE0692",
      "DL1PD8991",
      "DL1PD5025",
      "DL51GD2313",
      "DL1PD6089",
      "DL1PD4344",
      "DL1PD5895",
      "DL1PD6101",
      "DL1PD8840",
      "DL51EV9733",
      "DL1PD5901",
      "DL51EV3690",
      "DL1PD7554"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL1PD6166",
      "DL1PD5634",
      "DL1PD8944",
      "DL51GD2110",
      "DL51GD9622",
      "DL1PD5926",
      "DL1PD5217",
      "DL51GD2244",
      "DL1PD7557",
      "DL1PD8318",
      "DL1PD5879",
      "DL1PD4639",
      "DL51EV3166",
      "DL1PD7544",
      "DL1PD6042"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL1PD7570",
      "DL1PD5906",
      "DL1PD5952",
      "DL1PD5971",
      "DL1PD6005",
      "DL51GD9015",
      "DL1PD5913",
      "DL51EV3796",
      "DL51GD9171",
      "DL1PD9983",
      "DL1PD6368",
      "DL51GD8467",
      "DL1PD5731",
      "DL1PD7933",
      "DL1PD8856"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL1PD8979",
      "DL51GD3148",
      "DL1PD5536",
      "DL1PD8053",
      "DL1PD5616",
      "DL1PD9870",
      "DL1PD5894",
      "DL1PD4489",
      "DL1PD6020",
      "DL51EV3722",
      "DL51GD3283",
      "DL1PD5272",
      "DL1PD8746",
      "DL1PD4494",
      "DL1PD5941"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL1PD8335",
      "DL1PD7656",
      "DL1PD5882",
      "DL1PD5943",
      "DL1PD5899",
      "DL51GD2332",
      "DL1PD5505",
      "DL1PD5101",
      "DL1PD7866",
      "DL1PD5014",
      "DL1PD5194",
      "DL1PD5904",
      "DL1PD5162",
      "DL1PD5146",
      "DL1PD6801"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL1PD4831",
      "DL1PD6180",
      "DL51GD2790",
      "DL51GD2647",
      "DL1PE0182",
      "DL51GD2991",
      "DL1PD8897",
      "DL1PD6145",
      "DL51EV3574",
      "DL51EV1075",
      "DL1PD6030",
      "DL1PD5588",
      "DL51GD3114",
      "DL1PD9902",
      "DL1PD6088"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL1PD4275",
      "DL1PD7890",
      "DL51GD2123",
      "DL1PD9259",
      "DL1PD4916",
      "DL1PD5667",
      "DL1PD5389",
      "DL51EV2539",
      "DL51EV3788",
      "DL1PD8233",
      "DL1PD8838",
      "DL51GD2789",
      "DL51GD2310",
      "DL1PD5947",
      "DL1PD4302"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL1PE0291",
      "DL1PD8764",
      "DL1PD8288",
      "DL1PD8336",
      "DL1PD4617",
      "DL1PD4266",
      "DL1PD8841",
      "DL51GD8415",
      "DL51EV3794",
      "DL51EV1741",
      "DL1PD8355",
      "DL1PD5705",
      "DL1PD8225",
      "DL1PD5074",
      "DL51EV2633"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL1PD8271",
      "DL1PD4598",
      "DL1PD5391",
      "DL1PD4593",
      "DL1PE0661",
      "DL1PD7883",
      "DL1PD5234",
      "DL51GD8692",
      "DL1PD8447",
      "DL1PD8709",
      "DL51GD2906",
      "DL51GD3739",
      "DL1PD5373",
      "DL51EV3742",
      "DL1PD8650"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL51GD3781",
      "DL1PD4952",
      "DL1PD5810",
      "DL51GD9047",
      "DL51GD8756",
      "DL51EV3143",
      "DL1PD5881",
      "DL1PD5945",
      "DL1PD8845",
      "DL1PD4333",
      "DL1PD4618",
      "DL1PD4683",
      "DL51GD9012",
      "DL1PE0146",
      "DL1PD8240"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL1PD7908",
      "DL1PD4746",
      "DL1PD8403",
      "DL1PD4245",
      "DL1PD4603",
      "DL1PD8875",
      "DL1PE0103",
      "DL1PD8379",
      "DL51EV1728",
      "DL51GD8781",
      "DL1PD8287",
      "DL1PD4377",
      "DL51EV3583",
      "DL1PD8889",
      "DL1PD8184"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL1PD4590",
      "DL1PD9575",
      "DL1PD8471",
      "DL51EV3181",
      "DL51GD2243",
      "DL51GD3106",
      "DL1PD6168",
      "DL51EV3199",
      "DL1PD5177",
      "DL1PD5184",
      "DL51GD8917",
      "DL1PD5159",
      "DL51EV0123",
      "DL51GD4270",
      "DL51GD2691"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL1PD8222",
      "DL1PD8833",
      "DL1PD8257",
      "DL51GD9029",
      "DL51EV2058",
      "DL1PD9670",
      "DL1PD4859",
      "DL51GD2294",
      "DL51GD2323",
      "DL1PD8559",
      "DL51GD3146",
      "DL51EV3115",
      "DL1PD4540",
      "DL1PD9840",
      "DL1PD7499"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL1PD8785",
      "DL1PD8874",
      "DL1PE0664",
      "DL51EV3158",
      "DL1PD6877",
      "DL1PD4558",
      "DL1PD9625",
      "DL1PD8098",
      "DL51EV3045",
      "DL51GD2210",
      "DL1PD5229",
      "DL1PD8421",
      "DL51GD2283",
      "DL1PD8217",
      "DL51EV3123"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL1PD8303",
      "DL1PD6091",
      "DL51GD8594",
      "DL51EV3549",
      "DL51EV1784",
      "DL1PD4208",
      "DL1PD9920",
      "DL51GD3178",
      "DL1PD8773",
      "DL1PD8696",
      "DL51EV8675",
      "DL1PD4325",
      "DL1PD8463",
      "DL1PD5418",
      "DL1PD5312"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL51EV0184",
      "DL1PD8450",
      "DL51GD2038",
      "DL1PD5265",
      "DL51GD8606",
      "DL51EV2514",
      "DL1PD8562",
      "DL1PD5068",
      "DL1PD8416",
      "DL51GD2599",
      "DL51EV1680",
      "DL1PD5914",
      "DL1PD8417",
      "DL51EV3021",
      "DL1PD8150"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL1PD7859",
      "DL1PD5133",
      "DL1PD5619",
      "DL1PD9568",
      "DL51EV0143",
      "DL1PD5752",
      "DL1PD8452",
      "DL51GD9726",
      "DL1PD5806",
      "DL1PD8376",
      "DL1PD8811",
      "DL1PD8185",
      "DL1PD8612",
      "DL1PD8767",
      "DL1PD8007"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL1PD8362",
      "DL1PD8898",
      "DL1PD8425",
      "DL1PD5113",
      "DL1PD8810",
      "DL1PD8236",
      "DL1PD8432",
      "DL1PD8263",
      "DL1PD8253",
      "DL1PD8258",
      "DL51GD8538",
      "DL1PD8295",
      "DL1PD6178",
      "DL1PD9544",
      "DL51GD2544"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL1PD5915",
      "DL51GD2611",
      "DL1PD7617",
      "DL1PD6071",
      "DL1PD4429",
      "DL1PD4139",
      "DL51EV1762",
      "DL1PD7595",
      "DL51EV1875",
      "DL51GD4264",
      "DL1PD8929",
      "DL51GD2865",
      "DL51GD2257",
      "DL1PD7898",
      "DL1PD5203"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL51GD3182",
      "DL51GD8928",
      "DL1PD9574",
      "DL1PD7966",
      "DL1PD4235",
      "DL51GD2914",
      "DL51GD8979",
      "DL51GD8994",
      "DL1PD5009",
      "DL51GD3365",
      "DL51GD8944",
      "DL51GD2610",
      "DL51GD8942",
      "DL1PD5236",
      "DL51GD9206"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL1PD9552",
      "DL51GD3188",
      "DL1PD4973",
      "DL1PD6004",
      "DL1PD5949",
      "DL1PD8670",
      "DL51GD3065",
      "DL1PD5811",
      "DL51EV3210",
      "DL1PD4970",
      "DL1PD4655",
      "DL1PD7564",
      "DL1PD7511",
      "DL51GD8672",
      "DL51EV3262"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL1PD4913",
      "DL51GD9093",
      "DL51GD2643",
      "DL51GD8664",
      "DL51GD9003",
      "DL51EV1744",
      "DL1PD5763",
      "DL1PD5751",
      "DL1PD5912",
      "DL1PD5342",
      "DL1PD5966",
      "DL1PD8780",
      "DL51EV3131",
      "DL51GD3318",
      "DL1PD8775"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL1PD8198",
      "DL1PD5870",
      "DL1PD5479",
      "DL51EV1645",
      "DL1PD8315",
      "DL1PD8932",
      "DL1PD5938",
      "DL51EV3194",
      "DL1PD5795",
      "DL1PD8797",
      "DL51GD2068",
      "DL1PD4349",
      "DL51EV2885",
      "DL1PD5409",
      "DL1PD7556"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL1PD8255",
      "DL1PD5995",
      "DL1PD5596",
      "DL51GD2214",
      "DL1PD5262",
      "DL1PD4645",
      "DL1PD4522",
      "DL51GD2287",
      "DL51GD2248",
      "DL1PD7945",
      "DL1PD8864",
      "DL1PD8021",
      "DL51GD3915",
      "DL51EV9782",
      "DL1PD8228"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL1PD5900",
      "DL1PD6140",
      "DL51GD2389",
      "DL1PD5276",
      "DL1PD8781",
      "DL51GD4100",
      "DL1PD7171",
      "DL51EV9709",
      "DL1PD7533",
      "DL1PD8520",
      "DL1PD8740",
      "DL1PD7574",
      "DL1PD5739",
      "DL1PD8320",
      "DL1PD6164"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL1PD5375",
      "DL51GD8728",
      "DL51EV1069",
      "DL51EV9701",
      "DL51EV0861",
      "DL51GD8531",
      "DL51EV0957",
      "DL51GD8790",
      "DL51EV9746",
      "DL51EV9667",
      "DL51EV0952",
      "DL51GD8922",
      "DL51GD3294",
      "DL51EV1061",
      "DL1PD6059"
    ]
  },
  {
    "operation_date": "2026-11-22",
    "vehicle_list": [
      "DL51GD8741",
      "DL51EV9926",
      "DL1PD5176",
      "DL1PD4926",
      "DL51EV0674"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL1PD4960",
      "DL1PD4844",
      "DL1PD4884",
      "DL1PD4856",
      "DL1PD4778",
      "DL51GD3221",
      "DL51EV0830",
      "DL1PD5699",
      "DL1PD7226",
      "DL51GD9002",
      "DL1PD9487",
      "DL1PD4769",
      "DL51GD9659",
      "DL51GD9576",
      "DL1PD6060"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL1PD5984",
      "DL1PD8947",
      "DL51GD4061",
      "DL1PD5761",
      "DL51GD2908",
      "DL51GD2240",
      "DL51GD2303",
      "DL51GD9663",
      "DL1PE0578",
      "DL51EV1737",
      "DL1PD9789",
      "DL51GD2851",
      "DL1PD8755",
      "DL51EV3737",
      "DL1PD5705"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL51GD2604",
      "DL1PD6351",
      "DL1PD4188",
      "DL1PD5221",
      "DL1PD4986",
      "DL1PD8207",
      "DL1PD5681",
      "DL51EV1536",
      "DL51GD9014",
      "DL1PD4851",
      "DL1PD5124",
      "DL1PD4565",
      "DL1PD5515",
      "DL1PD7199",
      "DL1PD8304"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL1PD8363",
      "DL51GD9068",
      "DL1PD8903",
      "DL1PD5034",
      "DL1PD4989",
      "DL51GD9053",
      "DL1PD8233",
      "DL51GD9084",
      "DL51EV0816",
      "DL51EV3583",
      "DL51GD2258",
      "DL1PD9883",
      "DL1PD8729",
      "DL1PD5431",
      "DL51EV3154"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL51GD2223",
      "DL1PD4803",
      "DL1PD5076",
      "DL51GD9097",
      "DL51EV3554",
      "DL1PD5711",
      "DL1PD8379",
      "DL51GD9088",
      "DL1PD8958",
      "DL51GD2546",
      "DL1PD5621",
      "DL1PD7015",
      "DL1PD4842",
      "DL1PD8854",
      "DL51EV9987"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL51GD9161",
      "DL1PD5468",
      "DL51EV3193",
      "DL51GD9615",
      "DL1PD5992",
      "DL1PD5197",
      "DL1PD6044",
      "DL51GD8935",
      "DL1PD6016",
      "DL1PD8889",
      "DL51GD4210",
      "DL1PD5787",
      "DL1PD8784",
      "DL1PD4306",
      "DL1PD5025"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL51EV9659",
      "DL1PD5499",
      "DL1PD5907",
      "DL1PD5886",
      "DL1PD5553",
      "DL1PD6943",
      "DL1PD4746",
      "DL1PE0388",
      "DL1PD6062",
      "DL51EV2505",
      "DL1PD5452",
      "DL1PD6019",
      "DL1PD5833",
      "DL1PD8247",
      "DL51EV0674"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL1PD5997",
      "DL1PD8347",
      "DL1PD5985",
      "DL51GD9757",
      "DL1PD5514",
      "DL1PD8323",
      "DL51GD9081",
      "DL1PD7974",
      "DL1PD8319",
      "DL51GD2737",
      "DL51EV0895",
      "DL51EV3690",
      "DL1PD6110",
      "DL51GD9021",
      "DL1PD8213"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL1PD6428",
      "DL51GD3132",
      "DL51EV0491",
      "DL51GD2554",
      "DL1PD6015",
      "DL51GD2239",
      "DL1PD8226",
      "DL51GD2653",
      "DL1PD7526",
      "DL1PD5938",
      "DL51GD9596",
      "DL1PD6025",
      "DL1PD6053",
      "DL1PD4733",
      "DL1PD5698"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL1PD7196",
      "DL51EV3721",
      "DL1PD8189",
      "DL1PD8455",
      "DL1PD7811",
      "DL1PD4984",
      "DL1PD4950",
      "DL1PD8884",
      "DL1PE0434",
      "DL1PD6453",
      "DL51EV3200",
      "DL1PD5112",
      "DL1PD5088",
      "DL1PD8703",
      "DL1PD4612"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL1PD8831",
      "DL1PE0159",
      "DL1PD4248",
      "DL51GD9519",
      "DL1PD5614",
      "DL51EV3551",
      "DL1PD8369",
      "DL1PD5926",
      "DL1PD6116",
      "DL1PD5884",
      "DL1PD8251",
      "DL1PD8209",
      "DL1PD5157",
      "DL1PD8887",
      "DL1PD8922"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL1PD6003",
      "DL1PD4251",
      "DL1PD9985",
      "DL51GD8576",
      "DL51EV3377",
      "DL51GD9029",
      "DL1PD8300",
      "DL51GD9031",
      "DL51GD2694",
      "DL51GD9565",
      "DL1PD6125",
      "DL1PD5446",
      "DL1PD5098",
      "DL1PE0163",
      "DL1PD8182"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL1PD8439",
      "DL51EV0184",
      "DL1PD6442",
      "DL1PD8950",
      "DL51EV2686",
      "DL1PD4687",
      "DL51GD2984",
      "DL51GD9729",
      "DL1PD5129",
      "DL51EV3770",
      "DL51GD2228",
      "DL1PD5183",
      "DL1PD5640",
      "DL51EV8676",
      "DL1PD4674"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL1PD5943",
      "DL1PD6046",
      "DL51EV0408",
      "DL1PD5434",
      "DL51GD8917",
      "DL1PD8466",
      "DL51EV0231",
      "DL51EV0438",
      "DL1PD5975",
      "DL1PD5263",
      "DL1PD4760",
      "DL1PD8360",
      "DL1PD8815",
      "DL1PD5880",
      "DL1PD4603"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL51GD9044",
      "DL51EV2567",
      "DL1PD7214",
      "DL1PD5236",
      "DL51GD8969",
      "DL51GD4232",
      "DL1PD6011",
      "DL1PD5291",
      "DL1PD5272",
      "DL51GD2289",
      "DL1PD8805",
      "DL1PD8331",
      "DL1PD6853",
      "DL1PD4968",
      "DL1PD5302"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL1PD5281",
      "DL1PD5896",
      "DL51GD8719",
      "DL1PD6113",
      "DL1PD5670",
      "DL1PD4602",
      "DL1PD8253",
      "DL51EV3793",
      "DL1PD8310",
      "DL51EV0203",
      "DL51EV1622",
      "DL1PD5932",
      "DL1PD8478",
      "DL51GD9003",
      "DL1PD5287"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL51GD8525",
      "DL1PD5204",
      "DL1PD6117",
      "DL1PD6061",
      "DL1PD8783",
      "DL1PD9886",
      "DL1PD6030",
      "DL1PD6051",
      "DL1PD5400",
      "DL1PE0524",
      "DL1PD5757",
      "DL1PD5181",
      "DL1PD5389",
      "DL1PD8936",
      "DL1PD6070"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL51GD2547",
      "DL51EV3145",
      "DL1PD4321",
      "DL1PD8817",
      "DL1PD4922",
      "DL51EV9651",
      "DL51EV2041",
      "DL51GD2910",
      "DL1PD6157",
      "DL51EV0451",
      "DL1PD6043",
      "DL1PD8445",
      "DL1PD4711",
      "DL1PD7915",
      "DL51EV3718"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL1PD8364",
      "DL1PD8456",
      "DL1PD7622",
      "DL1PD5386",
      "DL1PD8302",
      "DL1PD9531",
      "DL1PD5325",
      "DL1PE0281",
      "DL51GD9077",
      "DL1PD5573",
      "DL1PD5432",
      "DL1PD4728",
      "DL51EV0447",
      "DL1PD7192",
      "DL1PD4712"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL1PD8280",
      "DL51EV0851",
      "DL1PD4814",
      "DL51EV3850",
      "DL1PD6068",
      "DL51GD3231",
      "DL1PD4737",
      "DL1PD4882",
      "DL51EV0298",
      "DL1PD5132",
      "DL1PE0132",
      "DL1PD4319",
      "DL51EV9643",
      "DL1PD8290",
      "DL1PD4277"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL1PD6123",
      "DL51GD4249",
      "DL1PD9884",
      "DL1PD8230",
      "DL51GD8747",
      "DL1PD6071",
      "DL1PD8197",
      "DL51GD3329",
      "DL51EV0897",
      "DL51GD2966",
      "DL1PD8152",
      "DL1PD4355",
      "DL1PD4706",
      "DL1PD4716",
      "DL1PD4672"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL1PD5712",
      "DL51GD3756",
      "DL1PD6219",
      "DL51GD9529",
      "DL1PD8334",
      "DL1PD5871",
      "DL1PD4697",
      "DL1PD6142",
      "DL51GD8911",
      "DL1PD9058",
      "DL51GD9099",
      "DL1PD5496",
      "DL1PD6452",
      "DL51GD9013",
      "DL1PD6128"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL51GD2971",
      "DL51EV4051",
      "DL1PD7999",
      "DL1PD6034",
      "DL1PD5909",
      "DL1PD4256",
      "DL51GD2230",
      "DL1PD5140",
      "DL1PD5883",
      "DL1PD5151",
      "DL1PD9486",
      "DL51GD9007",
      "DL1PD5810",
      "DL1PD8421",
      "DL1PD8504"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL1PD6050",
      "DL1PD8352",
      "DL1PD7536",
      "DL1PD4194",
      "DL51GD9622",
      "DL1PD8709",
      "DL51EV0631",
      "DL1PD6129",
      "DL51GD9060",
      "DL51EV1973",
      "DL1PD4186",
      "DL1PD6076",
      "DL1PD5418",
      "DL1PD4816",
      "DL1PD5991"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL1PD8505",
      "DL1PD8357",
      "DL1PD5887",
      "DL1PD4648",
      "DL1PD8875",
      "DL1PD5979",
      "DL51GD9089",
      "DL1PD6753",
      "DL51GD2691",
      "DL1PD4608",
      "DL1PD5415",
      "DL51EV3157",
      "DL51EV3555",
      "DL51EV1762",
      "DL1PD5154"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL51GD8994",
      "DL1PD5696",
      "DL1PD4919",
      "DL51GD9672",
      "DL1PD8358",
      "DL1PD5942",
      "DL1PD5654",
      "DL1PD5836",
      "DL1PD7981",
      "DL1PD5338",
      "DL51GD3349",
      "DL1PD8440",
      "DL1PD4750",
      "DL51EV8669",
      "DL51GD9610"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL1PD9919",
      "DL51EV1519",
      "DL1PD7563",
      "DL1PD9656",
      "DL51GD2287",
      "DL51GD3372",
      "DL1PD8450",
      "DL1PD5668",
      "DL51GD8963",
      "DL1PD8359",
      "DL1PD4839",
      "DL1PD4832",
      "DL1PD8321",
      "DL1PD8465",
      "DL51GD9284"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL1PD8761",
      "DL1PD9982",
      "DL1PD8974",
      "DL1PD8273",
      "DL1PD6134",
      "DL1PD5395",
      "DL1PD7361",
      "DL1PD8939",
      "DL51GD9063",
      "DL1PD8344",
      "DL51GD8417",
      "DL51EV2633",
      "DL1PD5161",
      "DL1PD6069",
      "DL1PD5247"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL1PD5135",
      "DL1PD8337",
      "DL1PD6127",
      "DL1PD6107",
      "DL1PD8234",
      "DL1PD6154",
      "DL1PD4847",
      "DL51GD8686",
      "DL51GD8413",
      "DL1PD8134",
      "DL1PD4346",
      "DL1PD5349",
      "DL1PD4561",
      "DL1PD5485",
      "DL51EV3045"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL1PD6137",
      "DL51GD9062",
      "DL1PD9984",
      "DL1PD8269",
      "DL51GD2235",
      "DL51EV0520",
      "DL1PD5470",
      "DL1PD5908",
      "DL1PD6377",
      "DL1PD5253",
      "DL51GD9057",
      "DL1PD4581",
      "DL1PD5012",
      "DL1PD5649",
      "DL51EV3750"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL51EV2009",
      "DL51GD2277",
      "DL51GD2358",
      "DL51GD9033",
      "DL1PD4314",
      "DL1PD5625",
      "DL1PD4594",
      "DL51GD2310",
      "DL51EV8675",
      "DL1PD5336",
      "DL1PD4598",
      "DL1PD8284",
      "DL1PD8754",
      "DL1PE0691",
      "DL1PD9384"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL1PD6199",
      "DL51GD9092",
      "DL1PD8774",
      "DL51EV3196",
      "DL1PD4546",
      "DL51GD8972",
      "DL1PE0303",
      "DL1PD5445",
      "DL51EV3062",
      "DL51GD9049",
      "DL1PD8821",
      "DL1PD5581",
      "DL1PD4591",
      "DL1PD8459",
      "DL1PD8722"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL1PD6006",
      "DL51GD2521",
      "DL51GD3720",
      "DL1PD7484",
      "DL1PD8355",
      "DL51GD9017",
      "DL1PD5474",
      "DL1PD8811",
      "DL1PD6126",
      "DL1PD8982",
      "DL51EV3245",
      "DL1PD5428",
      "DL1PD8404",
      "DL1PD4085",
      "DL51GD2219"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL51EV0884",
      "DL1PD6021",
      "DL1PD6035",
      "DL1PD8283",
      "DL1PD4630",
      "DL51EV0212",
      "DL51GD8549",
      "DL1PD4872",
      "DL1PD5737",
      "DL1PD5583",
      "DL1PE0665",
      "DL1PD4344",
      "DL1PD5056",
      "DL1PD8318",
      "DL1PD6395"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL51GD8681",
      "DL1PD4453",
      "DL1PD6037",
      "DL1PD8413",
      "DL51EV9715",
      "DL51GD9096",
      "DL1PD5462",
      "DL1PD8810",
      "DL1PD5137",
      "DL51GD3757",
      "DL1PD8883",
      "DL1PD4661",
      "DL51GD9678",
      "DL1PD4638",
      "DL51GD2285"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL1PD9778",
      "DL51EV2519",
      "DL51GD8942",
      "DL1PD6038",
      "DL1PD7929",
      "DL1PD5941",
      "DL1PD6752",
      "DL51GD9025",
      "DL1PD7958",
      "DL51GD9040",
      "DL1PD8457",
      "DL51GD8784",
      "DL1PD4330",
      "DL51GD9554",
      "DL1PD7262"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL1PD4463",
      "DL1PD6422",
      "DL1PD4891",
      "DL1PE0692",
      "DL51EV0821",
      "DL51GD9094",
      "DL1PD4811",
      "DL51EV3137",
      "DL51GD2385",
      "DL51GD9074",
      "DL51EV9794",
      "DL51EV4118",
      "DL1PD4926",
      "DL51EV1853",
      "DL1PD5859"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL51EV9706",
      "DL1PD6269",
      "DL1PD4197",
      "DL51GD8739",
      "DL1PD4633",
      "DL1PD8330",
      "DL1PD9537",
      "DL51GD8948",
      "DL1PD6108",
      "DL51GD8903",
      "DL1PD4800",
      "DL1PD5894",
      "DL51GD2283",
      "DL1PD5842",
      "DL51EV2515"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL1PD8775",
      "DL51EV1729",
      "DL1PD5178",
      "DL51GD9055",
      "DL1PD5960",
      "DL1PD7354",
      "DL51GD9009",
      "DL51GD2243",
      "DL1PD6135",
      "DL51GD9056",
      "DL1PD5634",
      "DL51GD2246",
      "DL1PD4317",
      "DL1PD8447",
      "DL51EV3209"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL1PD5944",
      "DL51GD8556",
      "DL51EV3034",
      "DL51EV2571",
      "DL1PD5488",
      "DL1PD6136",
      "DL1PD5376",
      "DL1PD4742",
      "DL1PD9948",
      "DL51GD8467",
      "DL1PD8901",
      "DL51EV3645",
      "DL1PD7554",
      "DL1PD9950",
      "DL1PD7544"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL1PD4489",
      "DL1PD7570",
      "DL1PD7491",
      "DL51GD8799",
      "DL1PD8730",
      "DL1PD7498",
      "DL1PD9534",
      "DL1PD4267",
      "DL1PD5330",
      "DL51EV3581",
      "DL1PD7568",
      "DL1PD4325",
      "DL51EV9738",
      "DL51GD2249",
      "DL1PD9259"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL1PD5974",
      "DL1PD8796",
      "DL1PD8218",
      "DL1PD6270",
      "DL1PD4284",
      "DL51GD9079",
      "DL1PD5910",
      "DL1PD5375",
      "DL1PD5888",
      "DL1PD4666",
      "DL1PD9892",
      "DL1PD5879",
      "DL1PD8839",
      "DL1PD5930",
      "DL51EV1704"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL1PD5952",
      "DL51GD2969",
      "DL1PD6041",
      "DL1PD4913",
      "DL51GD2544",
      "DL51GD2952",
      "DL1PD6089",
      "DL1PD5895",
      "DL1PD6144",
      "DL1PD6042",
      "DL1PD4776",
      "DL1PD7650",
      "DL1PD5854",
      "DL1PD6368",
      "DL51GD3246"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL1PD4793",
      "DL1PD6446",
      "DL51GD3186",
      "DL51EV1840",
      "DL51EV1784",
      "DL1PD5449",
      "DL51EV1748",
      "DL1PD5824",
      "DL51EV0926",
      "DL1PD4948",
      "DL1PD5814",
      "DL51EV1691",
      "DL1PD9952",
      "DL51EV3788",
      "DL51GD3226"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL1PD5437",
      "DL1PD4600",
      "DL51EV3106",
      "DL1PD8976",
      "DL1PD5920",
      "DL1PD5948",
      "DL1PD8281",
      "DL1PD5217",
      "DL1PD6067",
      "DL1PD8979",
      "DL1PD5167",
      "DL1PD5406",
      "DL1PD8050",
      "DL1PD5229",
      "DL1PD5933"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL1PD5340",
      "DL1PD8560",
      "DL1PD7236",
      "DL51EV3950",
      "DL1PD5893",
      "DL1PD9880",
      "DL1PD8853",
      "DL1PD4353",
      "DL1PD8793",
      "DL1PD6002",
      "DL1PD5971",
      "DL1PD4615",
      "DL51GD3175",
      "DL51EV3536",
      "DL1PD5853"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL51GD2959",
      "DL1PD5643",
      "DL1PD5160",
      "DL1PD5042",
      "DL1PD5144",
      "DL1PD6091",
      "DL51GD8974",
      "DL1PD5083",
      "DL51GD2389",
      "DL1PD5713",
      "DL1PD5578",
      "DL1PD5067",
      "DL1PD5189",
      "DL1PD4732",
      "DL51EV3105"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL1PD4491",
      "DL1PD5725",
      "DL1PD4234",
      "DL51EV4335",
      "DL1PD6708",
      "DL1PD5973",
      "DL1PD6005",
      "DL1PD5858",
      "DL1PD4258",
      "DL1PD4208",
      "DL1PD5864",
      "DL51EV1749",
      "DL1PD5860",
      "DL1PD4685",
      "DL51GD9280"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL51GD3122",
      "DL51GD2315",
      "DL51EV1719",
      "DL51EV3191",
      "DL51GD3130",
      "DL1PD9532",
      "DL51GD2016",
      "DL1PD4502",
      "DL51GD2537",
      "DL51EV3562",
      "DL51EV0154",
      "DL1PD9951",
      "DL1PD5728",
      "DL1PD7556",
      "DL1PD8972"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL1PD5116",
      "DL1PD5947",
      "DL1PD6180",
      "DL1PD9624",
      "DL51GD2205",
      "DL51EV9734",
      "DL51EV3796",
      "DL1PD4604",
      "DL1PD4237",
      "DL1PD8448",
      "DL1PD5914",
      "DL51EV2058",
      "DL1PD5172",
      "DL1PD4333",
      "DL51EV3141"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL1PD5101",
      "DL1PD4592",
      "DL1PD8336",
      "DL1PD5955",
      "DL51GD8664",
      "DL1PD5041",
      "DL1PD4665",
      "DL1PD8271",
      "DL1PD8391",
      "DL51GD2647",
      "DL1PD8047",
      "DL1PD8743",
      "DL1PD4479",
      "DL1PD5998",
      "DL1PD8295"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL1PD8943",
      "DL1PD5074",
      "DL1PD5391",
      "DL1PD8927",
      "DL1PD4588",
      "DL51EV1722",
      "DL1PE0661",
      "DL1PD8938",
      "DL51EV3709",
      "DL51EV3687",
      "DL1PD5450",
      "DL1PD8287",
      "DL51GD4270",
      "DL51GD2914",
      "DL1PD5753"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL51GD9696",
      "DL1PD6020",
      "DL51GD3106",
      "DL51GD8600",
      "DL1PE0102",
      "DL1PD5126",
      "DL1PD8238",
      "DL51GD2293",
      "DL1PD8802",
      "DL51GD2203",
      "DL51GD8998",
      "DL1PD6073",
      "DL1PD5071",
      "DL1PD9580",
      "DL1PD8397"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL51GD8701",
      "DL1PD5095",
      "DL51EV2514",
      "DL1PD7530",
      "DL51EV3618",
      "DL1PD8263",
      "DL1PD4139",
      "DL1PD8286",
      "DL1PD9730",
      "DL1PD7499",
      "DL51GD9047",
      "DL51EV3792",
      "DL1PD8585",
      "DL1PD5492",
      "DL51GD8568"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL1PD5945",
      "DL1PD8453",
      "DL1PD6022",
      "DL1PD4296",
      "DL1PD8820",
      "DL51GD9274",
      "DL1PD8751",
      "DL51EV3039",
      "DL51EV3160",
      "DL1PD8174",
      "DL1PD4269",
      "DL51GD9093",
      "DL51EV0829",
      "DL51GD8726",
      "DL51GD8530"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL51GD2504",
      "DL1PD8367",
      "DL1PD5110",
      "DL1PD4659",
      "DL51EV0123",
      "DL1PD8488",
      "DL1PE0664",
      "DL1PD8375",
      "DL51GD2323",
      "DL1PD6844",
      "DL51EV3179",
      "DL1PD5313",
      "DL1PD9921",
      "DL51EV2034",
      "DL51EV9761"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL51GD2790",
      "DL1PD4859",
      "DL51GD8597",
      "DL51GD9726",
      "DL1PD6168",
      "DL51GD9693",
      "DL1PD4245",
      "DL1PD6172",
      "DL51EV3677",
      "DL1PD5316",
      "DL51GD2211",
      "DL1PD9889",
      "DL1PD8215",
      "DL51EV2531",
      "DL51GD2148"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL1PD6174",
      "DL1PD8427",
      "DL1PD8276",
      "DL1PD8299",
      "DL51GD2613",
      "DL1PD8744",
      "DL1PE0374",
      "DL1PD6074",
      "DL51EV3307",
      "DL1PD8857",
      "DL51EV3940",
      "DL51GD2964",
      "DL1PD7501",
      "DL51GD3142",
      "DL51GD8532"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL1PD5184",
      "DL1PD8468",
      "DL1PD8231",
      "DL1PD5343",
      "DL1PD5823",
      "DL51EV2662",
      "DL1PD6012",
      "DL51EV3741",
      "DL51GD4264",
      "DL51GD2906",
      "DL1PD4981",
      "DL1PD5783",
      "DL51GD9012",
      "DL51GD8993",
      "DL51EV3324"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL1PD8225",
      "DL1PE0139",
      "DL51GD2551",
      "DL51EV2539",
      "DL51GD8919",
      "DL1PD5190",
      "DL51GD2731",
      "DL51EV3739",
      "DL1PD7914",
      "DL51GD2662",
      "DL51GD2297",
      "DL51EV3171",
      "DL1PD9506",
      "DL1PD7926",
      "DL1PD9109"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL1PD5306",
      "DL51EV3172",
      "DL1PD5638",
      "DL1PD5820",
      "DL51GD4277",
      "DL1PD5870",
      "DL1PD5104",
      "DL1PD4166",
      "DL1PD7502",
      "DL51EV3242",
      "DL1PD4429",
      "DL1PD6178",
      "DL51GD2643",
      "DL51GD1496",
      "DL51GD2278"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL1PD5203",
      "DL1PD7975",
      "DL1PD9105",
      "DL51GD8412",
      "DL51GD8924",
      "DL1PD9655",
      "DL51EV3008",
      "DL1PD7399",
      "DL51GD2342",
      "DL1PD8528",
      "DL1PD9545",
      "DL1PD9053",
      "DL51GD9059",
      "DL1PD8846",
      "DL51EV9765"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL1PD4586",
      "DL51GD9075",
      "DL1PD4831",
      "DL1PD8429",
      "DL1PD8068",
      "DL51EV0274",
      "DL1PD5133",
      "DL51EV4196",
      "DL51GD2321",
      "DL51EV3166",
      "DL1PD7534",
      "DL51GD3254",
      "DL1PD4982",
      "DL51EV1600",
      "DL51GD2987"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL51GD9042",
      "DL1PD4678",
      "DL1PD8270",
      "DL51EV3529",
      "DL1PD5165",
      "DL51GD2631",
      "DL1PD5192",
      "DL1PD9005",
      "DL1PD5176",
      "DL51GD2635",
      "DL1PD7327",
      "DL1PD8768",
      "DL51EV9983",
      "DL1PD4490",
      "DL1PD4799"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL51EV1793",
      "DL51EV3107",
      "DL1PD4878",
      "DL1PD8425",
      "DL1PD8324",
      "DL51GD8594",
      "DL1PD8267",
      "DL1PD8837",
      "DL1PD8184",
      "DL1PD5949",
      "DL1PD9980",
      "DL1PD4973",
      "DL1PD7547",
      "DL1PD4541",
      "DL51EV8699"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL51GD2944",
      "DL1PD7542",
      "DL1PD7133",
      "DL1PD6947",
      "DL1PD8326",
      "DL51GD9039",
      "DL1PD5735",
      "DL51EV4177",
      "DL1PD5342",
      "DL1PD8235",
      "DL1PD5959",
      "DL1PD4231",
      "DL51EV3812",
      "DL1PD8212",
      "DL1PD9960"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL51GD3105",
      "DL51GD4036",
      "DL51EV3255",
      "DL1PD8354",
      "DL1PD6173",
      "DL51GD2197",
      "DL51EV3155",
      "DL1PD7595",
      "DL51GD2276",
      "DL1PD8864",
      "DL1PD7486",
      "DL51GD3300",
      "DL1PD8097",
      "DL51EV3761",
      "DL1PD5397"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL1PD8443",
      "DL1PD8797",
      "DL1PD8885",
      "DL1PD5904",
      "DL1PD5032",
      "DL1PD5029",
      "DL1PD5912",
      "DL51GD3295",
      "DL1PD8878",
      "DL1PD5146",
      "DL51GD4042",
      "DL51EV3108",
      "DL1PD8799",
      "DL51GD3148",
      "DL1PD5970"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL1PD5690",
      "DL1PD5906",
      "DL1PD8746",
      "DL51EV9768",
      "DL1PD5901",
      "DL1PD7517",
      "DL1PD5950",
      "DL1PD6014",
      "DL51GD2284",
      "DL1PD7514",
      "DL1PD5145",
      "DL1PD5739",
      "DL1PD4537",
      "DL51GD3178",
      "DL1PD6063"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL1PD8351",
      "DL1PD8451",
      "DL51EV0861",
      "DL51GD9045",
      "DL51GD8531",
      "DL51EV9638",
      "DL51EV1069",
      "DL1PD5273",
      "DL51EV0957",
      "DL51EV9709",
      "DL51GD8541",
      "DL51GD8945",
      "DL51EV0952",
      "DL51GD3155",
      "DL51EV1061"
    ]
  },
  {
    "operation_date": "2026-11-23",
    "vehicle_list": [
      "DL51EV9733",
      "DL51GD8795",
      "DL51GD3208",
      "DL1PD5796",
      "DL1PD5689"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL1PD4960",
      "DL1PD4844",
      "DL1PD4884",
      "DL1PD4856",
      "DL1PD4778",
      "DL51GD9047",
      "DL1PD5761",
      "DL1PD7196",
      "DL1PD5699",
      "DL1PD5992",
      "DL1PD8947",
      "DL1PD9532",
      "DL51GD3246",
      "DL1PD9965",
      "DL51GD9063"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL51GD4270",
      "DL1PD8764",
      "DL1PD8750",
      "DL1PD5174",
      "DL51GD9659",
      "DL51GD2303",
      "DL51GD2240",
      "DL51GD9663",
      "DL51GD2321",
      "DL1PD5704",
      "DL51GD9529",
      "DL51GD9003",
      "DL51GD2604",
      "DL51GD9678",
      "DL1PD9429"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL1PD8903",
      "DL51EV3655",
      "DL51EV1536",
      "DL1PD5681",
      "DL1PD6016",
      "DL1PD5831",
      "DL51EV1645",
      "DL1PD5221",
      "DL1PD4188",
      "DL1PD8344",
      "DL1PD4986",
      "DL1PD8324",
      "DL1PD8271",
      "DL1PD6044",
      "DL51GD9031"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL1PD8258",
      "DL51GD9012",
      "DL1PD5381",
      "DL51GD2991",
      "DL1PD5124",
      "DL51GD9565",
      "DL51EV3776",
      "DL1PD4842",
      "DL51GD2931",
      "DL1PD8927",
      "DL51GD2789",
      "DL51GD9519",
      "DL1PD8769",
      "DL51GD9029",
      "DL1PD5431"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL1PD7214",
      "DL1PD5474",
      "DL1PD6019",
      "DL51GD2546",
      "DL51GD2908",
      "DL1PD9958",
      "DL1PD5224",
      "DL1PD8763",
      "DL1PD5293",
      "DL1PD5644",
      "DL1PD4803",
      "DL1PD8784",
      "DL51EV2034",
      "DL1PD5621",
      "DL51GD3132"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL1PD6351",
      "DL1PD5838",
      "DL51GD4210",
      "DL51EV3551",
      "DL51GD9799",
      "DL1PD7199",
      "DL1PD5833",
      "DL51GD8935",
      "DL1PD8448",
      "DL51EV3123",
      "DL1PD4306",
      "DL1PD5468",
      "DL1PD8328",
      "DL1PD6943",
      "DL1PD5112"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL1PD8182",
      "DL51GD9757",
      "DL1PD9466",
      "DL1PD5907",
      "DL1PD5446",
      "DL51EV0298",
      "DL51EV3596",
      "DL1PD6062",
      "DL51EV2505",
      "DL1PD4565",
      "DL51GD2518",
      "DL51GD2214",
      "DL1PD5499",
      "DL1PD6020",
      "DL51GD2363"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL1PD8303",
      "DL51GD8911",
      "DL1PD5985",
      "DL1PD5232",
      "DL51GD9161",
      "DL51GD3300",
      "DL51GD9596",
      "DL1PD8936",
      "DL1PD6110",
      "DL1PD5514",
      "DL51GD9081",
      "DL1PD8197",
      "DL1PD4769",
      "DL1PD8319",
      "DL1PD9976"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL1PD5157",
      "DL1PD5997",
      "DL1PD8709",
      "DL1PD6015",
      "DL1PD5287",
      "DL1PD5278",
      "DL51EV4173",
      "DL1PD8940",
      "DL1PD8807",
      "DL1PD8935",
      "DL51GD8789",
      "DL1PD6116",
      "DL1PD8333",
      "DL51GD9726",
      "DL1PD5938"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL1PD5493",
      "DL1PD7015",
      "DL1PD4612",
      "DL1PD9898",
      "DL1PD8731",
      "DL51EV0231",
      "DL1PD6428",
      "DL1PD8470",
      "DL1PD8284",
      "DL51GD3188",
      "DL1PD7811",
      "DL1PD6053",
      "DL51EV3334",
      "DL1PD6772",
      "DL51EV3796"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL1PD7514",
      "DL1PD4733",
      "DL51GD2239",
      "DL1PD4950",
      "DL1PD5059",
      "DL51GD8576",
      "DL1PD6125",
      "DL51EV3200",
      "DL51GD9062",
      "DL1PD8811",
      "DL1PD8783",
      "DL1PD5452",
      "DL1PD4251",
      "DL51GD2554",
      "DL51GD2694"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL51EV0184",
      "DL1PD5356",
      "DL51GD3739",
      "DL51GD2984",
      "DL51EV0438",
      "DL1PD5386",
      "DL1PE0269",
      "DL1PD4984",
      "DL1PD9923",
      "DL1PD6050",
      "DL51GD8969",
      "DL1PD5314",
      "DL1PD8846",
      "DL51GD8933",
      "DL1PD6028"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL1PD6378",
      "DL51EV1764",
      "DL1PD8283",
      "DL51GD9021",
      "DL1PD5088",
      "DL1PD8352",
      "DL1PD6442",
      "DL51EV0408",
      "DL1PD8831",
      "DL1PD8342",
      "DL1PD5882",
      "DL1PE0171",
      "DL51GD9672",
      "DL1PD7534",
      "DL51GD8525"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL1PD5601",
      "DL1PD8230",
      "DL51EV0491",
      "DL1PD9956",
      "DL1PD9699",
      "DL1PD6453",
      "DL51EV3741",
      "DL1PD5183",
      "DL51GD9206",
      "DL1PD8466",
      "DL1PD4760",
      "DL1PD4248",
      "DL51EV3197",
      "DL1PD6808",
      "DL51EV3343"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL1PD6877",
      "DL1PD5400",
      "DL1PD8209",
      "DL51EV0830",
      "DL1PD8889",
      "DL1PD6117",
      "DL1PD5880",
      "DL1PD6060",
      "DL1PD8210",
      "DL51EV0123",
      "DL1PD5698",
      "DL1PD8885",
      "DL51GD2289",
      "DL1PD5896",
      "DL1PD8273"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL1PD5960",
      "DL1PD5932",
      "DL51GD2910",
      "DL1PD7192",
      "DL1PD4603",
      "DL1PD4788",
      "DL51GD8903",
      "DL51GD8686",
      "DL1PD5984",
      "DL1PD5670",
      "DL1PD8378",
      "DL1PD5975",
      "DL1PD5204",
      "DL51GD2228",
      "DL1PD8806"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL1PD7867",
      "DL1PD5757",
      "DL1PD4712",
      "DL1PD4674",
      "DL1PD4814",
      "DL1PD5640",
      "DL51EV1622",
      "DL1PD8804",
      "DL51EV3554",
      "DL51EV2018",
      "DL51EV0895",
      "DL1PD5129",
      "DL1PD8309",
      "DL1PD5999",
      "DL51EV1973"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL1PD6157",
      "DL51GD2631",
      "DL1PD8829",
      "DL1PD9888",
      "DL1PD6030",
      "DL1PD7484",
      "DL51EV3674",
      "DL1PD5281",
      "DL1PD5132",
      "DL1PD8213",
      "DL1PE0102",
      "DL1PD7915",
      "DL1PD5106",
      "DL1PD8593",
      "DL51GD2282"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL1PD7226",
      "DL1PD7914",
      "DL1PD4352",
      "DL1PD8805",
      "DL1PD4816",
      "DL51GD8681",
      "DL1PD8950",
      "DL51EV0851",
      "DL51GD9696",
      "DL1PD9926",
      "DL51GD9284",
      "DL1PD7622",
      "DL1PD4882",
      "DL1PD8290",
      "DL1PD5325"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL51GD3226",
      "DL1PD8425",
      "DL1PD8939",
      "DL51EV0897",
      "DL1PD4687",
      "DL1PD8281",
      "DL1PD4321",
      "DL1PD5272",
      "DL1PD4277",
      "DL1PD8839",
      "DL51EV0816",
      "DL1PD4648",
      "DL1PD5151",
      "DL1PD5908",
      "DL1PD6034"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL1PD6358",
      "DL1PD7501",
      "DL51EV3176",
      "DL1PD9557",
      "DL1PD5496",
      "DL1PD5432",
      "DL51EV3687",
      "DL1PD4716",
      "DL1PD8890",
      "DL1PD6128",
      "DL1PD9882",
      "DL1PD4368",
      "DL51GD2521",
      "DL1PD8445",
      "DL51GD2966"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL1PD4697",
      "DL1PD4706",
      "DL1PD6002",
      "DL51GD9007",
      "DL1PE0366",
      "DL1PD6046",
      "DL51GD9097",
      "DL1PD6199",
      "DL1PD5306",
      "DL1PD8397",
      "DL51GD9084",
      "DL51GD9610",
      "DL51GD2851",
      "DL1PD7920",
      "DL1PD4793"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL51GD4293",
      "DL1PD6219",
      "DL1PD4723",
      "DL1PD8569",
      "DL1PD8229",
      "DL1PD6071",
      "DL1PD8250",
      "DL1PD5247",
      "DL1PD5712",
      "DL1PD4978",
      "DL51GD9554",
      "DL1PD8022",
      "DL1PD5154",
      "DL1PD7991",
      "DL1PD5389"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL1PD5696",
      "DL1PD7546",
      "DL51GD8417",
      "DL51EV0884",
      "DL1PD4186",
      "DL51GD9025",
      "DL1PD6395",
      "DL51GD3349",
      "DL51EV3562",
      "DL1PD7528",
      "DL51GD2951",
      "DL51EV2066",
      "DL1PD6017",
      "DL1PD6069",
      "DL1PD5583"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL1PD8477",
      "DL51EV3378",
      "DL1PD8504",
      "DL51GD9068",
      "DL1PD8426",
      "DL51GD8412",
      "DL1PD9530",
      "DL51GD8993",
      "DL51GD2635",
      "DL51EV3723",
      "DL1PD4839",
      "DL1PD5338",
      "DL51GD9615",
      "DL1PD6129",
      "DL51GD9074"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL1PD4221",
      "DL1PD5573",
      "DL1PD5836",
      "DL1PD8240",
      "DL1PD6270",
      "DL1PD8257",
      "DL1PD5144",
      "DL51EV3555",
      "DL1PD8225",
      "DL1PD9486",
      "DL1PD8315",
      "DL51GD9075",
      "DL1PD4367",
      "DL1PD8343",
      "DL1PD7542"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL1PD4747",
      "DL1PD6003",
      "DL1PD4627",
      "DL1PD7361",
      "DL1PD4989",
      "DL1PD9950",
      "DL1PD8286",
      "DL1PD4554",
      "DL1PD8845",
      "DL51EV1715",
      "DL51GD9044",
      "DL1PD6137",
      "DL51EV3034",
      "DL1PD5161",
      "DL1PD5953"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL1PD4284",
      "DL1PD4847",
      "DL51GD8948",
      "DL1PD4315",
      "DL1PD6179",
      "DL1PD9916",
      "DL51EV3537",
      "DL51EV1747",
      "DL1PD5937",
      "DL1PD8581",
      "DL1PD5336",
      "DL1PD4346",
      "DL1PD5461",
      "DL1PD4194",
      "DL1PD8357"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL1PD4561",
      "DL1PD5470",
      "DL51GD9092",
      "DL1PD5942",
      "DL51EV0212",
      "DL51GD8498",
      "DL1PD5012",
      "DL51GD3720",
      "DL51EV0520",
      "DL51EV1895",
      "DL1PD7975",
      "DL1PD8761",
      "DL51GD2257",
      "DL51EV2009",
      "DL1PD6037"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL1PD6377",
      "DL1PD6154",
      "DL1PD4956",
      "DL1PD9607",
      "DL1PD5450",
      "DL1PD5649",
      "DL1PE0641",
      "DL1PD8318",
      "DL1PD8820",
      "DL51GD2243",
      "DL51GD9622",
      "DL1PD6067",
      "DL51EV1600",
      "DL1PD6091",
      "DL1PD5329"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL1PD9560",
      "DL51GD2358",
      "DL51GD9089",
      "DL51GD2890",
      "DL1PD5995",
      "DL1PD5229",
      "DL51EV1722",
      "DL1PD9815",
      "DL1PD6107",
      "DL1PD5098",
      "DL1PD4591",
      "DL1PD7545",
      "DL51GD8606",
      "DL1PD8603",
      "DL51EV3062"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL1PD5445",
      "DL51EV3553",
      "DL1PD8775",
      "DL1PD4581",
      "DL1PD9570",
      "DL51EV3781",
      "DL51EV1732",
      "DL1PD4872",
      "DL1PD5959",
      "DL1PD4968",
      "DL1PD8379",
      "DL1PD6820",
      "DL51GD9079",
      "DL1PD5349",
      "DL51GD2534"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL51GD8799",
      "DL51GD9017",
      "DL1PD8774",
      "DL51GD8566",
      "DL1PD5771",
      "DL1PD8241",
      "DL1PD8458",
      "DL1PD8326",
      "DL51GD9033",
      "DL1PD5417",
      "DL51GD9057",
      "DL1PD5271",
      "DL51GD9056",
      "DL1PD4085",
      "DL1PD4594"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL1PD8164",
      "DL51EV0203",
      "DL1PD5872",
      "DL51GD8908",
      "DL51GD2244",
      "DL1PD6021",
      "DL1PD4453",
      "DL51GD9042",
      "DL1PD5083",
      "DL51GD2278",
      "DL51EV3722",
      "DL51EV3245",
      "DL51GD8919",
      "DL1PD5894",
      "DL1PD8302"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL51GD2548",
      "DL51EV9519",
      "DL51GD8924",
      "DL51EV1762",
      "DL1PD8857",
      "DL1PD4638",
      "DL51GD9059",
      "DL1PE0692",
      "DL51GD9049",
      "DL1PD4661",
      "DL1PD7908",
      "DL51EV3143",
      "DL51GD9055",
      "DL1PD8815",
      "DL1PD5634"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL1PD4463",
      "DL1PD8413",
      "DL51GD2248",
      "DL51GD9094",
      "DL51EV9796",
      "DL1PD7906",
      "DL1PD6038",
      "DL1PD6269",
      "DL51GD8994",
      "DL1PD4891",
      "DL51EV0821",
      "DL1PD8421",
      "DL1PD6126",
      "DL1PD6108",
      "DL1PD9548"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL1PD7034",
      "DL1PD5946",
      "DL1PD6135",
      "DL1PD9552",
      "DL1PD5286",
      "DL51GD8963",
      "DL1PD5941",
      "DL1PD8488",
      "DL51EV3746",
      "DL1PD5395",
      "DL1PD4811",
      "DL1PD4129",
      "DL1PD5092",
      "DL51GD9077",
      "DL1PD6160"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL1PD4633",
      "DL51EV2571",
      "DL51GD8972",
      "DL1PD5678",
      "DL51GD8995",
      "DL51GD2385",
      "DL51EV1519",
      "DL51GD2246",
      "DL1PD5178",
      "DL51EV3730",
      "DL1PD9778",
      "DL1PD8355",
      "DL1PD6089",
      "DL1PD5910",
      "DL1PD7934"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL1PD7656",
      "DL1PD9506",
      "DL51EV3618",
      "DL51EV3209",
      "DL1PD8799",
      "DL1PD4742",
      "DL1PD4285",
      "DL51GD8698",
      "DL1PD8942",
      "DL1PD5376",
      "DL1PD5488",
      "DL51GD9002",
      "DL51GD2599",
      "DL1PD4602",
      "DL1PD8243"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL51EV9738",
      "DL1PD5895",
      "DL1PD4913",
      "DL51EV3114",
      "DL1PD8901",
      "DL51GD8942",
      "DL1PD8075",
      "DL1PD4832",
      "DL51GD2250",
      "DL1PD8255",
      "DL51GD2068",
      "DL51EV1871",
      "DL51EV1721",
      "DL51EV1784",
      "DL1PD8285"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL1PD4878",
      "DL1PD7354",
      "DL51GD2294",
      "DL1PD4608",
      "DL1PD6008",
      "DL1PD9959",
      "DL51GD2395",
      "DL1PD8376",
      "DL1PD4749",
      "DL51EV1763",
      "DL1PD6041",
      "DL1PD6127",
      "DL1PD6059",
      "DL1PD5912",
      "DL1PD6393"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL1PD6042",
      "DL1PD5916",
      "DL51GD2279",
      "DL51EV3166",
      "DL1PD5879",
      "DL1PD5952",
      "DL51GD2692",
      "DL1PD8385",
      "DL1PD4629",
      "DL1PD6065",
      "DL1PD6061",
      "DL51EV1748",
      "DL1PD6005",
      "DL1PD5330",
      "DL1PD7533"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL1PD5146",
      "DL1PD5597",
      "DL1PD4993",
      "DL1PD5917",
      "DL1PD5998",
      "DL1PD4489",
      "DL1PD5536",
      "DL1PD7650",
      "DL1PD4523",
      "DL1PD7617",
      "DL1PD4750",
      "DL51GD2611",
      "DL1PD4948",
      "DL1PD4600",
      "DL1PD5884"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL1PD5890",
      "DL1PD8767",
      "DL1PD8941",
      "DL1PD6025",
      "DL1PD8863",
      "DL1PD4344",
      "DL1PD5881",
      "DL1PD5706",
      "DL1PD8694",
      "DL1PD8363",
      "DL1PD5821",
      "DL51GD2790",
      "DL51GD3122",
      "DL1PE0182",
      "DL51GD2647"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL1PD5614",
      "DL1PE0388",
      "DL51EV1865",
      "DL1PD8703",
      "DL1PD4302",
      "DL51GD3953",
      "DL1PD4235",
      "DL1PD6151",
      "DL51GD2235",
      "DL51EV3524",
      "DL1PD7564",
      "DL1PD4358",
      "DL51EV2539",
      "DL51GD3924",
      "DL1PD8550"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL1PD5657",
      "DL51EV3747",
      "DL1PD7499",
      "DL1PD8854",
      "DL51EV0674",
      "DL1PD8797",
      "DL1PD5667",
      "DL51GD2038",
      "DL51GD8781",
      "DL1PD4981",
      "DL1PD5244",
      "DL1PE0379",
      "DL51EV3154",
      "DL1PD6737",
      "DL51EV4080"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL1PD5014",
      "DL51GD2293",
      "DL1PD4588",
      "DL1PD7538",
      "DL51GD2259",
      "DL51GD2613",
      "DL51GD2205",
      "DL51GD2862",
      "DL1PD8259",
      "DL51GD9088",
      "DL1PD4598",
      "DL1PD9609",
      "DL1PD5515",
      "DL1PD7888",
      "DL1PD4665"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL51EV3570",
      "DL1PD7929",
      "DL1PD8207",
      "DL1PD5391",
      "DL51GD8692",
      "DL1PD8353",
      "DL1PD8307",
      "DL51GD8600",
      "DL1PE0661",
      "DL1PD8739",
      "DL1PD8961",
      "DL1PD9912",
      "DL1PD5067",
      "DL1PD4606",
      "DL51EV3168"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL51EV3171",
      "DL1PD8723",
      "DL1PD8875",
      "DL1PD5074",
      "DL51EV3851",
      "DL1PE0198",
      "DL1PD5637",
      "DL1PD4288",
      "DL1PD9058",
      "DL1PD4227",
      "DL51GD8954",
      "DL1PD8737",
      "DL51EV2552",
      "DL1PD9889",
      "DL1PD4245"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL1PD5945",
      "DL1PD9715",
      "DL1PD6140",
      "DL1PD5246",
      "DL1PD4919",
      "DL1PD9847",
      "DL51GD2562",
      "DL1PD8204",
      "DL1PD8469",
      "DL1PD8800",
      "DL1PD5218",
      "DL1PD5947",
      "DL1PD8327",
      "DL51GD8521",
      "DL1PD5940"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL1PD8263",
      "DL1PD8222",
      "DL51EV3118",
      "DL1PD9477",
      "DL51GD2323",
      "DL1PD8972",
      "DL51GD2737",
      "DL51GD9093",
      "DL1PD4792",
      "DL51EV3163",
      "DL51EV2515",
      "DL1PD5316",
      "DL1PD5920",
      "DL1PD8781",
      "DL1PD8915"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL1PD8751",
      "DL1PD8195",
      "DL51EV2543",
      "DL51EV1766",
      "DL51GD8516",
      "DL1PD8837",
      "DL51EV0829",
      "DL51EV0154",
      "DL1PD7502",
      "DL1PD8191",
      "DL1PD9259",
      "DL1PD4659",
      "DL1PD5312",
      "DL51GD2285",
      "DL51GD2310"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL1PD8439",
      "DL1PD8180",
      "DL1PD4926",
      "DL51GD2642",
      "DL1PD8179",
      "DL1PD5469",
      "DL51GD3105",
      "DL1PE0675",
      "DL51EV0447",
      "DL1PD9909",
      "DL51EV3705",
      "DL1PD5104",
      "DL1PD8849",
      "DL51EV2554",
      "DL1PD9760"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL51EV8680",
      "DL1PD6178",
      "DL1PE0117",
      "DL1PD9985",
      "DL1PD8402",
      "DL1PD8898",
      "DL1PD5009",
      "DL1PD4859",
      "DL51EV3138",
      "DL1PD7918",
      "DL51EV1729",
      "DL1PD8206",
      "DL1PD8313",
      "DL1PD8725",
      "DL51GD9099"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL51GD3111",
      "DL1PD8736",
      "DL51GD3308",
      "DL1PD6052",
      "DL1PD4256",
      "DL51EV3180",
      "DL51GD2238",
      "DL1PD6100",
      "DL1PD8359",
      "DL51GD8409",
      "DL1PD5111",
      "DL51GD8518",
      "DL1PD7367",
      "DL1PD8447",
      "DL51GD2690"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL51EV1660",
      "DL1PD5259",
      "DL1PD5760",
      "DL51EV3108",
      "DL1PD6379",
      "DL51GD2569",
      "DL51EV4118",
      "DL1PD5133",
      "DL1PD5197",
      "DL1PD8235",
      "DL1PD6123",
      "DL51GD3976",
      "DL1PD8356",
      "DL51GD2969",
      "DL1PD8321"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL51GD4100",
      "DL1PD8360",
      "DL1PD9742",
      "DL51GD4046",
      "DL1PD6177",
      "DL1PE0489",
      "DL1PD5184",
      "DL1PD8323",
      "DL51EV3261",
      "DL1PD5883",
      "DL51EV3677",
      "DL1PD4580",
      "DL1PD8459",
      "DL1PD8390",
      "DL1PD8443"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL51GD8691",
      "DL1PD7526",
      "DL1PD9571",
      "DL1PD7937",
      "DL51GD2342",
      "DL51GD8512",
      "DL51GD9040",
      "DL1PD4429",
      "DL1PD7866",
      "DL1PD8472",
      "DL1PD5200",
      "DL51EV9784",
      "DL1PD9527",
      "DL1PD4211",
      "DL1PD8660"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL1PD4988",
      "DL51GD2504",
      "DL51EV2527",
      "DL1PD8288",
      "DL1PD4655",
      "DL1PD9943",
      "DL51GD2731",
      "DL1PD8826",
      "DL1PD9574",
      "DL1PD4347",
      "DL1PD7945",
      "DL51GD9009",
      "DL1PD5165",
      "DL1PD8252",
      "DL1PD5203"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL1PD7869",
      "DL51EV2518",
      "DL51GD8590",
      "DL1PD9951",
      "DL1PD8184",
      "DL51GD3347",
      "DL1PD5578",
      "DL1PD4582",
      "DL51GD8523",
      "DL1PD9069",
      "DL1PD8375",
      "DL1PD5189",
      "DL1PD7595",
      "DL51GD9060",
      "DL1PD8231"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL1PD5711",
      "DL51GD2218",
      "DL51EV3265",
      "DL51GD9013",
      "DL1PD5735",
      "DL1PD5273",
      "DL1PD6801",
      "DL51GD3178",
      "DL1PD9005",
      "DL51GD8956",
      "DL1PD4973",
      "DL51GD9071",
      "DL1PD8212",
      "DL51GD3369",
      "DL1PD6142"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL1PD5977",
      "DL1PD8233",
      "DL1PD9093",
      "DL1PD5135",
      "DL1PD8364",
      "DL1PD5905",
      "DL1PD8096",
      "DL51EV3834",
      "DL1PD5739",
      "DL51GD2283",
      "DL51EV3194",
      "DL1PD8198",
      "DL51GD3260",
      "DL1PD5842",
      "DL1PD6035"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL1PD5118",
      "DL51EV3883",
      "DL51EV1800",
      "DL1PD5904",
      "DL1PD8189",
      "DL1PD8253",
      "DL51GD2942",
      "DL1PD9940",
      "DL51EV3028",
      "DL1PD5025",
      "DL51GD2284",
      "DL1PD4485",
      "DL51GD2197",
      "DL51EV2859",
      "DL1PD8835"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL51GD2530",
      "DL1PD8842",
      "DL1PD8362",
      "DL51EV3384",
      "DL1PD5918",
      "DL51GD2223",
      "DL1PD6006",
      "DL1PD8680",
      "DL1PD5795",
      "DL1PD8793",
      "DL51GD2959",
      "DL1PD8944",
      "DL1PD6004",
      "DL1PD4525",
      "DL1PD5913"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL1PD5919",
      "DL1PD6174",
      "DL1PD7556",
      "DL51GD3345",
      "DL1PD8816",
      "DL51GD3756",
      "DL51GD2987",
      "DL1PD5373",
      "DL1PD8428",
      "DL1PD7486",
      "DL1PD5886",
      "DL1PD5738",
      "DL1PD6234",
      "DL1PD4987",
      "DL1PD9042"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL51EV2581",
      "DL1PD5462",
      "DL1PD8292",
      "DL51EV1069",
      "DL1PD6708",
      "DL51GD8541",
      "DL51GD8537",
      "DL51EV0861",
      "DL51EV0957",
      "DL1PD5575",
      "DL51GD8726",
      "DL51EV9610",
      "DL51EV0952",
      "DL51GD3365",
      "DL51EV9848"
    ]
  },
  {
    "operation_date": "2026-11-24",
    "vehicle_list": [
      "DL51EV1061",
      "DL51EV9652",
      "DL1PD6691",
      "DL51GD8676",
      "DL1PD5638",
      "DL1PD5110",
      "DL1PD5718",
      "DL1PD5264",
      "DL1PD5409"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL1PD4960",
      "DL1PD4844",
      "DL1PD4884",
      "DL1PD4856",
      "DL1PD4778",
      "DL1PD9674",
      "DL51GD2303",
      "DL51GD2240",
      "DL51GD2321",
      "DL1PD5992",
      "DL51EV0447",
      "DL1PD8947",
      "DL1PD5761",
      "DL1PD9900",
      "DL1PD8927"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL1PD4769",
      "DL51EV0212",
      "DL51EV2522",
      "DL51GD9659",
      "DL51GD4061",
      "DL51GD9029",
      "DL51EV8685",
      "DL1PD5705",
      "DL1PD8755",
      "DL1PD5984",
      "DL51GD9678",
      "DL51GD3221",
      "DL1PD6016",
      "DL1PD8915",
      "DL51EV0851"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL1PD5418",
      "DL1PD8353",
      "DL1PD5124",
      "DL1PD7015",
      "DL1PD8236",
      "DL1PD4188",
      "DL1PD8973",
      "DL1PD6060",
      "DL1PD8379",
      "DL1PD8942",
      "DL1PD7564",
      "DL1PD7214",
      "DL51GD2604",
      "DL1PD4842",
      "DL1PD6351"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL1PD5681",
      "DL51EV1792",
      "DL51EV3551",
      "DL51GD2546",
      "DL1PD4986",
      "DL51EV3723",
      "DL51GD2979",
      "DL1PD5051",
      "DL1PD5711",
      "DL1PD5076",
      "DL51GD9062",
      "DL51GD9063",
      "DL1PD8391",
      "DL1PD8972",
      "DL51GD2285"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL51GD9021",
      "DL1PD5431",
      "DL51GD9757",
      "DL51EV0123",
      "DL1PD4851",
      "DL1PD9934",
      "DL1PD6019",
      "DL51EV3175",
      "DL51EV3141",
      "DL51GD8935",
      "DL1PD5221",
      "DL1PD4565",
      "DL1PD8359",
      "DL51GD9042",
      "DL51GD4210"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL51GD9565",
      "DL1PD4803",
      "DL51EV3709",
      "DL1PD8784",
      "DL1PD6726",
      "DL1PD5468",
      "DL1PD7199",
      "DL1PD6943",
      "DL1PD4306",
      "DL1PD5112",
      "DL51GD2642",
      "DL1PD5025",
      "DL1PD8936",
      "DL1PD6709",
      "DL1PD4981"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL51GD2148",
      "DL1PD9741",
      "DL1PD5452",
      "DL1PD6428",
      "DL51GD9799",
      "DL1PD5886",
      "DL1PD5499",
      "DL1PD5278",
      "DL1PD5881",
      "DL1PD8938",
      "DL1PD5985",
      "DL51EV0674",
      "DL1PE0562",
      "DL1PD5287",
      "DL1PD5446"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL1PD6025",
      "DL1PD7574",
      "DL1PD5833",
      "DL51EV0830",
      "DL51EV2505",
      "DL1PD5126",
      "DL1PD7545",
      "DL1PD6110",
      "DL1PD8427",
      "DL51GD9031",
      "DL1PD4251",
      "DL1PD8360",
      "DL51GD9081",
      "DL1PD8319",
      "DL1PD6040"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL51GD8998",
      "DL1PD6015",
      "DL1PD6051",
      "DL51GD2239",
      "DL51GD8576",
      "DL1PD4984",
      "DL1PD5437",
      "DL1PD8328",
      "DL1PD8955",
      "DL1PD5098",
      "DL51GD2691",
      "DL51GD2554",
      "DL51GD8556",
      "DL1PD5485",
      "DL1PD6062"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL1PD5997",
      "DL51GD9055",
      "DL1PD4656",
      "DL1PD5938",
      "DL51EV3524",
      "DL1PD6116",
      "DL1PD8352",
      "DL1PD5157",
      "DL1PD8455",
      "DL51GD9049",
      "DL1PD7354",
      "DL1PD7196",
      "DL1PD7811",
      "DL51EV3154",
      "DL1PD4733"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL1PD6053",
      "DL1PD6157",
      "DL1PD4267",
      "DL1PE0159",
      "DL1PD6046",
      "DL1PD5995",
      "DL1PD9898",
      "DL1PD5614",
      "DL51EV3200",
      "DL51EV0154",
      "DL1PD5342",
      "DL51EV3796",
      "DL1PD8793",
      "DL1PD8639",
      "DL51EV0438"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL1PD5640",
      "DL1PD8703",
      "DL1PD8333",
      "DL51GD2694",
      "DL51GD9002",
      "DL1PD4950",
      "DL1PD7536",
      "DL1PD8863",
      "DL51GD9060",
      "DL1PD5621",
      "DL1PD5088",
      "DL1PD6378",
      "DL1PD6113",
      "DL1PE0198",
      "DL51GD8993"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL1PD5838",
      "DL51GD2310",
      "DL51EV3177",
      "DL1PD4375",
      "DL51GD8969",
      "DL1PD6453",
      "DL1PD8369",
      "DL1PD9950",
      "DL51EV0184",
      "DL1PD6442",
      "DL1PD6028",
      "DL1PD9742",
      "DL1PD4603",
      "DL1PD5975",
      "DL51GD2984"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL51GD8525",
      "DL51EV3730",
      "DL51GD9218",
      "DL1PD5129",
      "DL1PD4687",
      "DL1PD8215",
      "DL1PD8466",
      "DL51EV0408",
      "DL1PD8267",
      "DL1PD5183",
      "DL1PD5698",
      "DL1PD4760",
      "DL1PD8680",
      "DL1PD7966",
      "DL51GD9077"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL51EV8686",
      "DL1PD5831",
      "DL1PD7192",
      "DL51GD2249",
      "DL1PD5293",
      "DL51EV3562",
      "DL1PD8212",
      "DL51GD8933",
      "DL1PD5236",
      "DL1PD8351",
      "DL1PD6853",
      "DL1PD5389",
      "DL1PD5601",
      "DL1PD6011",
      "DL1PD5880"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL1PD8355",
      "DL1PD8842",
      "DL1PD5866",
      "DL1PD5406",
      "DL1PD5670",
      "DL51EV2662",
      "DL1PD4968",
      "DL1PD4321",
      "DL1PD4674",
      "DL51GD9554",
      "DL1PD4510",
      "DL1PD8448",
      "DL1PD9259",
      "DL51GD4232",
      "DL51GD9088"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL1PD4369",
      "DL1PD8350",
      "DL1PD5932",
      "DL1PD5573",
      "DL1PD5896",
      "DL1PD5272",
      "DL1PD4277",
      "DL1PD5204",
      "DL1PD5314",
      "DL1PD6004",
      "DL51EV3144",
      "DL1PD4712",
      "DL1PD5144",
      "DL1PD6123",
      "DL51EV3590"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL1PD8230",
      "DL1PD6117",
      "DL1PD6174",
      "DL51EV0895",
      "DL1PD5302",
      "DL51GD9047",
      "DL51EV2560",
      "DL1PD7226",
      "DL51GD8686",
      "DL1PD4284",
      "DL1PD4648",
      "DL1PD5386",
      "DL51GD3369",
      "DL1PD4919",
      "DL1PD8783"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL1PD8406",
      "DL1PD5757",
      "DL1PD9727",
      "DL1PD7557",
      "DL51EV9681",
      "DL1PD5893",
      "DL1PD5106",
      "DL51GD2289",
      "DL1PD6068",
      "DL1PD7914",
      "DL1PD6219",
      "DL1PD8071",
      "DL1PD8800",
      "DL51GD4074",
      "DL1PD8433"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL1PD8226",
      "DL1PD8839",
      "DL1PD9435",
      "DL51GD2217",
      "DL1PD9772",
      "DL1PD5432",
      "DL51EV0451",
      "DL51EV3715",
      "DL1PD4194",
      "DL51GD3303",
      "DL51EV9643",
      "DL1PE0206",
      "DL1PD4882",
      "DL1PD9912",
      "DL1PD8290"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL1PD5325",
      "DL51GD8903",
      "DL51GD2910",
      "DL51EV3750",
      "DL51EV0816",
      "DL1PD4716",
      "DL51GD2653",
      "DL1PD8829",
      "DL1PD5151",
      "DL51EV0897",
      "DL1PD5983",
      "DL1PD6358",
      "DL1PD5140",
      "DL1PD6034",
      "DL1PD9777"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL51GD9663",
      "DL1PD6030",
      "DL1PD6128",
      "DL1PD5515",
      "DL1PD8364",
      "DL1PD4747",
      "DL1PD4697",
      "DL1PD4816",
      "DL1PD6071",
      "DL1PD4608",
      "DL51EV2018",
      "DL51GD8719",
      "DL1PD8421",
      "DL1PD4256",
      "DL1PD5909"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL1PD5712",
      "DL51EV3781",
      "DL1PD8730",
      "DL1PD8310",
      "DL1PD4352",
      "DL51GD9057",
      "DL51EV3172",
      "DL51GD2283",
      "DL1PD8535",
      "DL51GD9003",
      "DL51GD9025",
      "DL1PD8335",
      "DL1PD8271",
      "DL1PD8318",
      "DL1PD7552"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL51GD3132",
      "DL1PD4706",
      "DL1PD8332",
      "DL1PD6129",
      "DL1PD5979",
      "DL1PD4186",
      "DL1PD8014",
      "DL1PD5944",
      "DL1PD5349",
      "DL1PD8896",
      "DL51GD2971",
      "DL1PD4874",
      "DL1PD5247",
      "DL1PD8392",
      "DL51EV3324"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL1PD5496",
      "DL1PD5281",
      "DL1PD5917",
      "DL1PD5865",
      "DL1PD6041",
      "DL1PD9582",
      "DL1PD5415",
      "DL1PD8209",
      "DL51GD9007",
      "DL1PD8739",
      "DL1PD8410",
      "DL51GD3345",
      "DL1PD8903",
      "DL51EV3766",
      "DL51EV2030"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL1PD4221",
      "DL1PD4561",
      "DL51GD9059",
      "DL1PD5696",
      "DL1PD8939",
      "DL51GD8551",
      "DL51GD9610",
      "DL1PD5381",
      "DL1PD5882",
      "DL51EV9768",
      "DL1PD6050",
      "DL51EV1631",
      "DL1PD6017",
      "DL51GD4281",
      "DL51GD8417"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL51GD2966",
      "DL1PD5154",
      "DL1PD8754",
      "DL1PD4989",
      "DL1PD7943",
      "DL1PD7978",
      "DL51GD9084",
      "DL51GD9622",
      "DL1PD5820",
      "DL51GD2258",
      "DL51EV3516",
      "DL51EV1748",
      "DL1PD8337",
      "DL1PD4581",
      "DL51GD9044"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL1PD4839",
      "DL1PD5836",
      "DL51GD9033",
      "DL1PD9545",
      "DL1PD5942",
      "DL51EV2633",
      "DL1PD8775",
      "DL1PD5338",
      "DL51GD2931",
      "DL1PD6844",
      "DL1PD8321",
      "DL1PD8252",
      "DL1PD8233",
      "DL51GD9726",
      "DL1PD5333"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL1PD8202",
      "DL51EV0203",
      "DL1PD9656",
      "DL1PD6708",
      "DL1PD5161",
      "DL1PD6069",
      "DL51GD9672",
      "DL51GD9696",
      "DL1PD4346",
      "DL1PD4847",
      "DL51GD2259",
      "DL1PD4857",
      "DL1PD5012",
      "DL51GD9014",
      "DL1PD5336"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL1PD5461",
      "DL51EV0884",
      "DL1PD8315",
      "DL1PD6134",
      "DL1PD6127",
      "DL1PD5462",
      "DL1PD6137",
      "DL1PD6107",
      "DL1PD5649",
      "DL1PD4969",
      "DL1PD8950",
      "DL1PD7917",
      "DL1PD4377",
      "DL51EV0520",
      "DL1PD9906"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL51EV3569",
      "DL1PD6067",
      "DL51GD9009",
      "DL51EV2515",
      "DL1PD6154",
      "DL1PD5470",
      "DL1PD5348",
      "DL1PE0641",
      "DL1PD9894",
      "DL1PD8190",
      "DL1PD8887",
      "DL51GD2358",
      "DL51GD9519",
      "DL1PD6037",
      "DL51EV2892"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL1PD8213",
      "DL1PD4591",
      "DL1PD5428",
      "DL1PD6006",
      "DL51EV3062",
      "DL1PD9523",
      "DL1PD8047",
      "DL51EV3794",
      "DL1PD6377",
      "DL1PD4788",
      "DL1PD9484",
      "DL1PD8847",
      "DL1PD7514",
      "DL1PD4676",
      "DL51GD2246"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL1PD8628",
      "DL1PD4661",
      "DL1PD6003",
      "DL51EV3118",
      "DL51GD9075",
      "DL1PD8885",
      "DL1PD5474",
      "DL51GD8606",
      "DL51EV1784",
      "DL1PD4602",
      "DL51GD3747",
      "DL1PD8243",
      "DL51GD2534",
      "DL51EV3701",
      "DL1PD5889"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL51GD4237",
      "DL1PD4463",
      "DL1PD5528",
      "DL51EV3245",
      "DL51GD8972",
      "DL1PD8032",
      "DL1PD8276",
      "DL51GD8784",
      "DL1PD5949",
      "DL1PD4638",
      "DL1PD9944",
      "DL1PD8458",
      "DL1PD4330",
      "DL1PD4594",
      "DL1PD6108"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL1PD5933",
      "DL51GD9284",
      "DL1PD6021",
      "DL1PD4872",
      "DL1PD4814",
      "DL51GD8505",
      "DL1PD5750",
      "DL51EV3745",
      "DL51GD8568",
      "DL1PD7361",
      "DL1PD6757",
      "DL51GD9596",
      "DL1PD8722",
      "DL51EV0829",
      "DL51GD4036"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL51GD8924",
      "DL51GD2248",
      "DL51GD2278",
      "DL1PD6038",
      "DL1PD4085",
      "DL1PD6199",
      "DL51GD9013",
      "DL51EV3185",
      "DL1PD8309",
      "DL51GD9529",
      "DL51GD8917",
      "DL1PD8413",
      "DL1PD7908",
      "DL1PD8780",
      "DL51EV0231"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL51GD2254",
      "DL51GD9094",
      "DL1PD8228",
      "DL51GD8919",
      "DL51EV1793",
      "DL1PD5643",
      "DL51GD9040",
      "DL1PE0692",
      "DL51EV9926",
      "DL1PD8420",
      "DL1PD4453",
      "DL1PD6395",
      "DL1PD4315",
      "DL1PD8185",
      "DL1PD6269"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL1PD4811",
      "DL51EV0298",
      "DL51EV0821",
      "DL1PD5894",
      "DL1PD8932",
      "DL51EV1519",
      "DL1PD4891",
      "DL51GD2862",
      "DL51EV3769",
      "DL1PD4633",
      "DL51GD9092",
      "DL51EV3176",
      "DL1PD5791",
      "DL1PD6135",
      "DL1PD5150"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL51EV9765",
      "DL51EV1820",
      "DL1PD4832",
      "DL51GD9097",
      "DL51GD2908",
      "DL51GD9017",
      "DL51GD8760",
      "DL1PD5395",
      "DL1PD4129",
      "DL1PD5536",
      "DL1PD5375",
      "DL51EV1786",
      "DL1PD8853",
      "DL1PD5184",
      "DL51GD8415"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL1PD5910",
      "DL51GD8963",
      "DL1PD9962",
      "DL51EV9727",
      "DL1PD7926",
      "DL51EV3850",
      "DL1PD5488",
      "DL1PD5921",
      "DL1PD5895",
      "DL1PD4630",
      "DL51GD3300",
      "DL1PD6089",
      "DL51GD9068",
      "DL1PD4554",
      "DL1PD5178"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL51EV3209",
      "DL1PD5445",
      "DL51GD8594",
      "DL1PD9533",
      "DL1PD9169",
      "DL1PD5041",
      "DL51EV1763",
      "DL1PD5242",
      "DL1PD6002",
      "DL1PD7535",
      "DL51EV3741",
      "DL1PD6270",
      "DL1PD4513",
      "DL1PD4742",
      "DL1PD8343"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL1PD8471",
      "DL1PD6104",
      "DL1PD6008",
      "DL1PD5514",
      "DL51GD3348",
      "DL51GD2223",
      "DL1PD6039",
      "DL1PD6768",
      "DL51GD8911",
      "DL1PD5376",
      "DL1PD4296",
      "DL1PD4506",
      "DL1PD5977",
      "DL1PD5912",
      "DL51EV2523"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL51GD2692",
      "DL1PD8891",
      "DL1PD5961",
      "DL1PD7538",
      "DL51GD2975",
      "DL1PD6042",
      "DL1PD5337",
      "DL51EV1849",
      "DL1PD8432",
      "DL1PD8302",
      "DL1PD6368",
      "DL51GD9039",
      "DL1PD4948",
      "DL1PD5648",
      "DL1PD7482"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL1PD4489",
      "DL51GD2211",
      "DL1PD5948",
      "DL1PD5779",
      "DL1PD5920",
      "DL1PD7491",
      "DL1PD4368",
      "DL1PD5952",
      "DL1PD6452",
      "DL1PD5229",
      "DL51EV3581",
      "DL1PD6393",
      "DL1PD5911",
      "DL51GD2016",
      "DL1PD6005"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL1PD8211",
      "DL1PD4749",
      "DL1PD8807",
      "DL1PD5479",
      "DL1PD8976",
      "DL1PD5937",
      "DL1PD8840",
      "DL1PD4779",
      "DL1PD5892",
      "DL1PD8279",
      "DL1PD8127",
      "DL1PD5340",
      "DL1PD5635",
      "DL1PD5974",
      "DL1PD4577"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL1PD6020",
      "DL1PD4355",
      "DL1PD8817",
      "DL1PD4600",
      "DL51GD2638",
      "DL51GD2964",
      "DL1PD6085",
      "DL1PD9758",
      "DL1PD4540",
      "DL1PD6010",
      "DL51GD2337",
      "DL1PD5955",
      "DL1PD5607",
      "DL1PD8326",
      "DL1PD5284"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL1PD8208",
      "DL1PD4344",
      "DL1PD9949",
      "DL1PD7622",
      "DL1PD5323",
      "DL1PD8375",
      "DL1PD6234",
      "DL1PD4926",
      "DL1PD5067",
      "DL1PD4878",
      "DL1PD5879",
      "DL1PD6160",
      "DL1PD5946",
      "DL51GD2790",
      "DL51GD2631"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL51EV3358",
      "DL1PD8380",
      "DL51GD3122",
      "DL51GD3114",
      "DL1PD9974",
      "DL51GD2537",
      "DL1PD8856",
      "DL1PD8940",
      "DL51GD4270",
      "DL1PD5947",
      "DL51GD3130",
      "DL1PD4358",
      "DL51EV9987",
      "DL1PD6044",
      "DL1PD4334"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL1PD6088",
      "DL1PD8378",
      "DL51EV2558",
      "DL51GD2365",
      "DL1PD5449",
      "DL1PD8250",
      "DL1PD8180",
      "DL1PD7502",
      "DL1PD8342",
      "DL51EV2058",
      "DL1PD5244",
      "DL1PD9942",
      "DL1PD4604",
      "DL1PD8961",
      "DL51EV3107"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL1PD4598",
      "DL1PD8397",
      "DL1PD5653",
      "DL1PD7487",
      "DL51EV3950",
      "DL51GD8974",
      "DL51GD2518",
      "DL51EV3560",
      "DL1PD4673",
      "DL1PD5906",
      "DL1PD8732",
      "DL1PD4588",
      "DL1PD8283",
      "DL51GD2345",
      "DL51GD9615"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL1PE0661",
      "DL51EV3529",
      "DL1PD5391",
      "DL1PD8404",
      "DL1PD7891",
      "DL1PD9389",
      "DL1PD8956",
      "DL1PD5087",
      "DL1PD8295",
      "DL1PD4479",
      "DL51EV3191",
      "DL51GD9576",
      "DL51GD8600",
      "DL1PD5588",
      "DL1PD5923"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL1PD6835",
      "DL1PD5950",
      "DL51GD8664",
      "DL51GD4277",
      "DL51GD2373",
      "DL51EV2581",
      "DL51GD2944",
      "DL1PD8875",
      "DL1PD8231",
      "DL1PD6846",
      "DL51EV4118",
      "DL1PD9886",
      "DL1PD8898",
      "DL51EV3198",
      "DL1PD9719"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL51GD9096",
      "DL51GD2548",
      "DL51EV3555",
      "DL1PD7888",
      "DL1PD9982",
      "DL1PD5945",
      "DL1PD8284",
      "DL1PD4665",
      "DL1PD8238",
      "DL51GD2282",
      "DL51GD2252",
      "DL1PD8222",
      "DL51EV1726",
      "DL51GD2376",
      "DL1PD4988"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL1PD5262",
      "DL51EV3166",
      "DL1PD5732",
      "DL1PD8189",
      "DL51GD3231",
      "DL1PD7989",
      "DL1PD9903",
      "DL1PD8492",
      "DL1PD4672",
      "DL51EV2567",
      "DL51EV9753",
      "DL1PD5748",
      "DL1PD8277",
      "DL1PD9918",
      "DL1PD8742"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL1PD9889",
      "DL1PD8377",
      "DL1PD6793",
      "DL51EV0491",
      "DL51GD8549",
      "DL1PD4667",
      "DL51EV3014",
      "DL1PD8767",
      "DL1PD5875",
      "DL1PE0675",
      "DL1PD4216",
      "DL1PD6877",
      "DL51GD9099",
      "DL1PD5313",
      "DL51EV3733"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL1PD7499",
      "DL51GD9093",
      "DL51GD2937",
      "DL51GD8698",
      "DL1PD6142",
      "DL1PD4131",
      "DL1PE0117",
      "DL1PD8849",
      "DL51GD9534",
      "DL1PD5259",
      "DL1PD4859",
      "DL51EV3764",
      "DL1PD8198",
      "DL51GD3365",
      "DL51GD2363"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL1PD6168",
      "DL1PD6172",
      "DL51EV2519",
      "DL51EV3609",
      "DL51GD8739",
      "DL51EV3541",
      "DL1PD8736",
      "DL51GD8994",
      "DL1PD7938",
      "DL51GD2327",
      "DL51EV3120",
      "DL51GD9053",
      "DL51GD2243",
      "DL1PD5789",
      "DL1PD5943"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL1PD4119",
      "DL1PD7546",
      "DL51EV3674",
      "DL1PD5174",
      "DL1PD6340",
      "DL51GD8756",
      "DL1PD8797",
      "DL1PD8304",
      "DL1PD8909",
      "DL1PD8344",
      "DL51GD2689",
      "DL51GD2987",
      "DL1PD4373",
      "DL51GD2890",
      "DL51EV3188"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL1PD7935",
      "DL1PD9519",
      "DL51GD9206",
      "DL1PD8592",
      "DL51GD2521",
      "DL51GD2969",
      "DL1PD5888",
      "DL51GD3206",
      "DL1PD8906",
      "DL1PD6409",
      "DL51EV0143",
      "DL1PE0566",
      "DL1PD6063",
      "DL1PD5450",
      "DL1PD9592"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL51GD3971",
      "DL51EV1527",
      "DL51GD8566",
      "DL51GD8768",
      "DL1PD5253",
      "DL51GD3238",
      "DL1PD5616",
      "DL51EV3883",
      "DL1PD4102",
      "DL1PD8452",
      "DL1PD4429",
      "DL51EV1729",
      "DL51GD3995",
      "DL1PD5089",
      "DL1PD9914"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL1PD9559",
      "DL51GD2257",
      "DL51GD9161",
      "DL1PD6151",
      "DL1PD7526",
      "DL51GD1496",
      "DL1PD5704",
      "DL1PD4927",
      "DL1PD4274",
      "DL51GD8622",
      "DL51EV1865",
      "DL1PD8982",
      "DL51EV3277",
      "DL51GD2228",
      "DL51GD9056"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL51EV0538",
      "DL1PD8390",
      "DL1PD7568",
      "DL51EV3702",
      "DL51GD8516",
      "DL1PD4347",
      "DL51EV3280",
      "DL51GD9089",
      "DL1PD5017",
      "DL1PD6450",
      "DL51GD2825",
      "DL51EV3181",
      "DL1PD5203",
      "DL1PD8843",
      "DL1PD8241"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL1PD8005",
      "DL1PD8255",
      "DL1PD7870",
      "DL1PD9789",
      "DL51GD2635",
      "DL1PD8207",
      "DL1PD5005",
      "DL1PD9069",
      "DL51GD2952",
      "DL1PD4982",
      "DL51GD3182",
      "DL1PD6126",
      "DL1PD8161",
      "DL1PD4780",
      "DL51GD8936"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL1PD8253",
      "DL1PD5176",
      "DL1PD5908",
      "DL1PD5689",
      "DL1PD9884",
      "DL51GD9012",
      "DL1PD4331",
      "DL51EV3162",
      "DL1PD4245",
      "DL51EV3196",
      "DL1PD8445",
      "DL1PD7012",
      "DL51GD2942",
      "DL1PD8879",
      "DL51GD8590"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL51EV3224",
      "DL51GD2216",
      "DL1PD8563",
      "DL1PD9840",
      "DL51EV9074",
      "DL51GD3148",
      "DL1PD8579",
      "DL51GD9079",
      "DL1PD4973",
      "DL1PD8128",
      "DL1PD7533",
      "DL1PD5735",
      "DL1PD5558",
      "DL1PD5981",
      "DL1PD5042"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL51GD8409",
      "DL1PD8810",
      "DL51EV1459",
      "DL51EV3384",
      "DL51EV3714",
      "DL1PD8197",
      "DL51GD2530",
      "DL1PD8806",
      "DL1PD8357",
      "DL1PD5845",
      "DL51EV3265",
      "DL1PD8270",
      "DL1PD8296",
      "DL51EV1727",
      "DL1PD8805"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL51GD2342",
      "DL1PD6164",
      "DL1PD8835",
      "DL1PD8883",
      "DL1PD8358",
      "DL1PD5135",
      "DL1PD5120",
      "DL1PD5507",
      "DL51GD3111",
      "DL51GD2250",
      "DL1PD9774",
      "DL51GD2507",
      "DL1PD7617",
      "DL51GD2520",
      "DL1PD7556"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL1PD8855",
      "DL1PD7999",
      "DL1PD5856",
      "DL51GD2218",
      "DL1PD5959",
      "DL1PD8258",
      "DL1PD8894",
      "DL1PD5829",
      "DL1PD7528",
      "DL1PD5133",
      "DL1PD9528",
      "DL1PD7740",
      "DL1PD4658",
      "DL1PD9173",
      "DL1PD5700"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL1PD7954",
      "DL1PD5963",
      "DL1PD7974",
      "DL51GD2389",
      "DL1PD5091",
      "DL1PD5927",
      "DL1PD7945",
      "DL1PD5162",
      "DL1PD5113",
      "DL1PD5097",
      "DL1PD5274",
      "DL1PD8544",
      "DL1PD5964",
      "DL1PD6073",
      "DL1PD6422"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL1PD5936",
      "DL51EV9888",
      "DL1PD5651",
      "DL1PD5034",
      "DL1PD6035",
      "DL1PD5014",
      "DL1PD4885",
      "DL51GD9048",
      "DL1PD5919",
      "DL51GD9234",
      "DL51EV9718",
      "DL51EV0861",
      "DL1PD5783",
      "DL51EV1069",
      "DL51GD8795"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL51EV9756",
      "DL51GD8541",
      "DL51GD8680",
      "DL51EV0957",
      "DL1PD5954",
      "DL1PD5883",
      "DL51EV9736",
      "DL51EV0952",
      "DL51GD3396",
      "DL51EV9707",
      "DL51EV1127",
      "DL1PD5100",
      "DL51GD8710",
      "DL51GD2662",
      "DL51EV9726"
    ]
  },
  {
    "operation_date": "2026-11-25",
    "vehicle_list": [
      "DL1PD5872",
      "DL1PD5797"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL1PD4960",
      "DL1PD4844",
      "DL1PD4884",
      "DL1PD4856",
      "DL1PD9672",
      "DL1PD4778",
      "DL51EV0447",
      "DL1PD5992",
      "DL51GD9659",
      "DL51EV0830",
      "DL1PD8863",
      "DL1PD8947",
      "DL1PD9965",
      "DL1PD6060",
      "DL1PD7199"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL51GD2303",
      "DL51GD3775",
      "DL51GD2310",
      "DL51GD3221",
      "DL1PD5418",
      "DL51EV3179",
      "DL51EV3519",
      "DL51GD2321",
      "DL1PD4565",
      "DL1PD5221",
      "DL51EV0408",
      "DL1PD4188",
      "DL1PD8967",
      "DL1PD5699",
      "DL1PD5485"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL1PD5761",
      "DL1PD8344",
      "DL1PD8915",
      "DL51GD9021",
      "DL51GD9088",
      "DL1PD5681",
      "DL51GD9047",
      "DL1PD8212",
      "DL1PD5124",
      "DL51GD9060",
      "DL51GD2604",
      "DL1PD5704",
      "DL1PD6016",
      "DL51EV0851",
      "DL1PD8751"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL1PD8240",
      "DL1PD4851",
      "DL51EV1761",
      "DL1PD7214",
      "DL1PD8376",
      "DL1PD5984",
      "DL1PD4986",
      "DL51GD2285",
      "DL1PD5076",
      "DL1PD4842",
      "DL51GD9678",
      "DL51GD9663",
      "DL51GD2546",
      "DL1PD4878",
      "DL51EV3529"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL51GD9089",
      "DL51EV8634",
      "DL1PD4746",
      "DL1PD4628",
      "DL1PD5431",
      "DL1PD5621",
      "DL1PD7934",
      "DL51GD3132",
      "DL51EV0884",
      "DL1PD5468",
      "DL1PD8839",
      "DL1PD4803",
      "DL51GD8441",
      "DL51GD4210",
      "DL51EV3200"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL51EV9875",
      "DL51EV0123",
      "DL51GD2518",
      "DL1PD8938",
      "DL51GD9031",
      "DL1PD5871",
      "DL1PD5644",
      "DL1PD8222",
      "DL1PD8784",
      "DL1PD5437",
      "DL1PD6943",
      "DL1PD5833",
      "DL1PD9698",
      "DL51EV2573",
      "DL51EV9987"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL1PD5705",
      "DL1PD5995",
      "DL1PD8238",
      "DL1PD5514",
      "DL1PD6110",
      "DL1PD8932",
      "DL1PD6116",
      "DL51EV2505",
      "DL1PD7196",
      "DL51EV3742",
      "DL51GD9079",
      "DL1PD8361",
      "DL1PD5892",
      "DL1PD6019",
      "DL1PD5499"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL1PD8335",
      "DL1PD8350",
      "DL1PD5287",
      "DL51GD2554",
      "DL1PD4306",
      "DL1PD5091",
      "DL1PD5985",
      "DL1PD8304",
      "DL1PD9596",
      "DL1PD6015",
      "DL1PD8363",
      "DL1PD8766",
      "DL51GD2230",
      "DL1PD6351",
      "DL1PD5452"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL1PD5112",
      "DL1PD8226",
      "DL51EV4173",
      "DL1PD8440",
      "DL51GD9096",
      "DL1PD6062",
      "DL51EV0895",
      "DL1PD8625",
      "DL1PD5938",
      "DL1PD4554",
      "DL1PD5997",
      "DL51GD2258",
      "DL1PD4950",
      "DL51EV0821",
      "DL1PD4251"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL1PD9918",
      "DL1PD7226",
      "DL1PD6100",
      "DL1PD8236",
      "DL1PD4612",
      "DL51GD9081",
      "DL1PD5838",
      "DL51GD3300",
      "DL51GD8933",
      "DL1PD5698",
      "DL1PD8952",
      "DL1PD5144",
      "DL51GD8789",
      "DL51EV2662",
      "DL51EV0829"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL1PD6053",
      "DL1PE0159",
      "DL1PD4733",
      "DL51EV3193",
      "DL1PD4248",
      "DL1PD6378",
      "DL1PD8252",
      "DL1PD8296",
      "DL1PD6125",
      "DL1PD4273",
      "DL51EV0438",
      "DL51GD2239",
      "DL1PD5640",
      "DL1PD6442",
      "DL1PD8369"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL1PD5880",
      "DL1PD5088",
      "DL51EV0897",
      "DL1PD5614",
      "DL51GD4232",
      "DL1PD8847",
      "DL51GD8994",
      "DL1PE0199",
      "DL1PD6453",
      "DL1PD4984",
      "DL51EV3747",
      "DL1PD8455",
      "DL1PD7811",
      "DL51EV0425",
      "DL1PD9820"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL51GD9044",
      "DL51GD9059",
      "DL1PD6028",
      "DL1PD5975",
      "DL1PD6428",
      "DL1PD8783",
      "DL1PD6067",
      "DL1PD7192",
      "DL1PD4687",
      "DL51GD8969",
      "DL1PD4510",
      "DL1PD5886",
      "DL51EV3796",
      "DL1PD8842",
      "DL1PD6046"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL51EV3751",
      "DL1PD7022",
      "DL1PD4674",
      "DL1PD8781",
      "DL51GD2694",
      "DL1PD8831",
      "DL51GD2984",
      "DL51GD8726",
      "DL51GD9565",
      "DL1PD5601",
      "DL1PD8450",
      "DL1PD7976",
      "DL51EV2009",
      "DL1PD9959",
      "DL51GD2289"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL1PD6784",
      "DL51GD9554",
      "DL1PD4968",
      "DL1PD5314",
      "DL1PD5896",
      "DL51GD8525",
      "DL1PD8244",
      "DL51EV3108",
      "DL51GD2635",
      "DL1PD8330",
      "DL51GD9757",
      "DL1PD4760",
      "DL1PD8466",
      "DL1PD6123",
      "DL1PE0176"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL1PD8841",
      "DL1PD5604",
      "DL1PD5293",
      "DL1PD6790",
      "DL1PD4321",
      "DL1PD6113",
      "DL1PD5932",
      "DL51GD9615",
      "DL1PD5857",
      "DL1PD5907",
      "DL1PD8856",
      "DL1PD7985",
      "DL1PD5272",
      "DL1PD5183",
      "DL1PD8503"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL51GD9077",
      "DL1PD5741",
      "DL1PD4712",
      "DL1PD6117",
      "DL1PD7514",
      "DL1PD4919",
      "DL51GD2689",
      "DL1PD5386",
      "DL1PD6877",
      "DL51EV4118",
      "DL1PD6008",
      "DL51GD2910",
      "DL1PD6065",
      "DL1PD4277",
      "DL1PD5757"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL51EV1622",
      "DL51GD9519",
      "DL1PD4194",
      "DL51EV0298",
      "DL1PD4369",
      "DL1PD8815",
      "DL1PD8202",
      "DL1PD7015",
      "DL51EV3158",
      "DL1PD6777",
      "DL1PD5406",
      "DL1PD8823",
      "DL1PD7622",
      "DL1PD5204",
      "DL1PD4648"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL51GD2261",
      "DL1PD5389",
      "DL1PD6157",
      "DL1PD8443",
      "DL1PD8448",
      "DL1PD8927",
      "DL1PD8290",
      "DL51GD9074",
      "DL1PD9933",
      "DL51GD4016",
      "DL1PD5325",
      "DL51GD8686",
      "DL1PD4581",
      "DL51GD4277",
      "DL51EV9686"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL1PD5432",
      "DL1PE0134",
      "DL51GD8903",
      "DL51GD8409",
      "DL1PD6068",
      "DL1PD5711",
      "DL1PD4882",
      "DL1PD5496",
      "DL51GD9284",
      "DL51EV8669",
      "DL1PD4716",
      "DL1PD5981",
      "DL1PD5132",
      "DL1PD7554",
      "DL1PD8940"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL51EV3864",
      "DL51EV0816",
      "DL51GD2690",
      "DL1PD6050",
      "DL1PD8309",
      "DL1PD8321",
      "DL1PD8490",
      "DL1PD6358",
      "DL1PD6002",
      "DL1PD5151",
      "DL1PD5343",
      "DL1PD5573",
      "DL1PD5908",
      "DL51GD8911",
      "DL51EV2030"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL1PD8269",
      "DL1PD6037",
      "DL1PD6034",
      "DL1PD8472",
      "DL1PD8887",
      "DL1PD4314",
      "DL1PD6069",
      "DL1PD8213",
      "DL1PD6726",
      "DL1PD4602",
      "DL1PD4269",
      "DL51GD2280",
      "DL1PD4816",
      "DL51GD9610",
      "DL51GD2966"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL1PD8161",
      "DL1PD6128",
      "DL1PD9546",
      "DL1PD5712",
      "DL51EV3177",
      "DL1PD8799",
      "DL1PD5670",
      "DL1PD6270",
      "DL1PD5434",
      "DL1PD9924",
      "DL1PD8342",
      "DL51EV3553",
      "DL51GD9063",
      "DL1PD4186",
      "DL1PD6097"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL51GD3349",
      "DL1PD5899",
      "DL1PD6107",
      "DL1PD5129",
      "DL1PD4697",
      "DL1PD6452",
      "DL1PD5140",
      "DL51EV3572",
      "DL1PD7924",
      "DL1PD6450",
      "DL51GD9007",
      "DL1PD8367",
      "DL51GD2737",
      "DL1PD6129",
      "DL1PD8891"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL1PD7526",
      "DL1PD8401",
      "DL1PD8307",
      "DL51GD9686",
      "DL1PD4352",
      "DL51GD2235",
      "DL1PD5415",
      "DL1PD5889",
      "DL1PD9486",
      "DL51GD9529",
      "DL1PD5349",
      "DL1PD4706",
      "DL1PD6422",
      "DL1PD8229",
      "DL51EV3157"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL1PD8896",
      "DL1PD5247",
      "DL51GD2642",
      "DL1PD6003",
      "DL1PD5381",
      "DL1PD5330",
      "DL1PD5836",
      "DL1PD8357",
      "DL1PD4608",
      "DL51GD2547",
      "DL51GD9799",
      "DL1PD8562",
      "DL51EV0203",
      "DL1PD9259",
      "DL1PD5056"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL51EV1729",
      "DL1PD7536",
      "DL1PD4346",
      "DL1PD5696",
      "DL51GD8417",
      "DL1PD6017",
      "DL1PD5326",
      "DL1PD4839",
      "DL1PD8233",
      "DL1PD8447",
      "DL1PD8785",
      "DL1PD8215",
      "DL1PD5338",
      "DL1PD8326",
      "DL1PD5930"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL51EV1548",
      "DL1PD5316",
      "DL1PD5638",
      "DL1PD5336",
      "DL51GD2876",
      "DL1PD4603",
      "DL1PD8909",
      "DL1PD9946",
      "DL1PD6708",
      "DL1PD6134",
      "DL1PD5154",
      "DL51GD8948",
      "DL51GD8919",
      "DL51EV3107",
      "DL51GD9084"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL1PD8285",
      "DL1PD7973",
      "DL1PD8459",
      "DL1PD5940",
      "DL51EV3562",
      "DL1PD9530",
      "DL1PD6137",
      "DL1PD5942",
      "DL1PD8356",
      "DL1PD4847",
      "DL1PD5706",
      "DL1PD4989",
      "DL51EV0520",
      "DL1PD5135",
      "DL1PD5161"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL1PD8220",
      "DL1PD8829",
      "DL1PD4344",
      "DL51GD9025",
      "DL1PD6127",
      "DL1PD6377",
      "DL51GD9057",
      "DL51EV3034",
      "DL51EV3378",
      "DL51GD2228",
      "DL1PE0664",
      "DL51EV0184",
      "DL51GD9013",
      "DL1PD9560",
      "DL1PD5012"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL51GD8998",
      "DL51EV3583",
      "DL51GD9075",
      "DL1PD9962",
      "DL1PD9545",
      "DL51EV0212",
      "DL1PD6219",
      "DL1PD5462",
      "DL51EV2512",
      "DL1PD5461",
      "DL1PD5083",
      "DL1PD5470",
      "DL1PD8767",
      "DL51GD2215",
      "DL51GD2951"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL1PD4561",
      "DL51GD9099",
      "DL1PD5428",
      "DL51GD9033",
      "DL51GD9055",
      "DL1PD5933",
      "DL51EV1600",
      "DL1PD8838",
      "DL1PD8362",
      "DL1PD8723",
      "DL1PD4288",
      "DL1PD7486",
      "DL51GD9042",
      "DL51EV3062",
      "DL51GD9009"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL1PD4594",
      "DL51EV3245",
      "DL51EV3538",
      "DL1PD4965",
      "DL1PD8288",
      "DL51GD8974",
      "DL1PD9957",
      "DL51GD3134",
      "DL1PD5649",
      "DL1PD4606",
      "DL1PD6178",
      "DL51EV3126",
      "DL1PD8890",
      "DL1PD5474",
      "DL1PD4463"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL1PD5446",
      "DL1PD8893",
      "DL51GD2148",
      "DL1PD5190",
      "DL51GD8784",
      "DL51GD9017",
      "DL1PD4661",
      "DL1PD5909",
      "DL1PD6006",
      "DL1PD8458",
      "DL1PD4315",
      "DL51EV1784",
      "DL1PD7361",
      "DL1PD9384",
      "DL1PD4591"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL1PD6021",
      "DL51EV1439",
      "DL1PD5897",
      "DL1PD4330",
      "DL1PD8336",
      "DL1PD5445",
      "DL1PD8250",
      "DL1PD5634",
      "DL1PD8353",
      "DL1PD6154",
      "DL1PD4872",
      "DL1PD5194",
      "DL51GD8556",
      "DL51GD2278",
      "DL51GD8936"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL1PD6038",
      "DL1PD8216",
      "DL51EV1895",
      "DL1PD5819",
      "DL1PD4355",
      "DL1PD4676",
      "DL1PD5253",
      "DL1PD5395",
      "DL51GD9206",
      "DL51GD9094",
      "DL51GD9672",
      "DL1PD5810",
      "DL51EV1827",
      "DL51GD9726",
      "DL1PD8675"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL51GD3798",
      "DL1PD7034",
      "DL51GD9097",
      "DL1PE0692",
      "DL1PD4638",
      "DL51GD4042",
      "DL1PD8333",
      "DL1PD5450",
      "DL1PD8442",
      "DL51EV0231",
      "DL51EV9851",
      "DL51GD8917",
      "DL1PD5953",
      "DL1PD4327",
      "DL1PD6269"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL1PD6680",
      "DL1PD7926",
      "DL51GD2385",
      "DL51EV0491",
      "DL51GD8942",
      "DL1PD8413",
      "DL51GD2527",
      "DL1PD6041",
      "DL1PD7482",
      "DL1PD8391",
      "DL51EV0154",
      "DL1PD4221",
      "DL1PD4197",
      "DL1PD4615",
      "DL1PD4811"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL1PD8680",
      "DL51EV1748",
      "DL1PD6693",
      "DL51GD2908",
      "DL51GD9062",
      "DL51GD9056",
      "DL51GD9068",
      "DL1PD6135",
      "DL1PD5894",
      "DL51GD8972",
      "DL1PD6089",
      "DL1PD6108",
      "DL1PD5178",
      "DL51GD9012",
      "DL1PD5944"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL1PD8320",
      "DL1PD9730",
      "DL1PD4633",
      "DL51GD8747",
      "DL1PD5488",
      "DL1PD7656",
      "DL51EV1762",
      "DL1PD7491",
      "DL51GD8415",
      "DL1PD7870",
      "DL1PD9523",
      "DL51GD2507",
      "DL51EV2501",
      "DL1PD4129",
      "DL51EV3655"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL51GD2254",
      "DL51GD3303",
      "DL1PD6136",
      "DL51EV1519",
      "DL1PD4742",
      "DL1PD4453",
      "DL51EV9738",
      "DL1PD5236",
      "DL1PD4891",
      "DL1PD9074",
      "DL1PD5695",
      "DL1PD6020",
      "DL1PD6043",
      "DL1PD4769",
      "DL51GD2068"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL51GD3345",
      "DL1PD5799",
      "DL1PD5278",
      "DL51GD9596",
      "DL1PD5895",
      "DL1PD8154",
      "DL51GD8537",
      "DL1PD5928",
      "DL1PD8197",
      "DL51GD2110",
      "DL1PD4489",
      "DL1PD8504",
      "DL1PD5879",
      "DL51GD2313",
      "DL51GD8795"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL51EV3213",
      "DL51EV3196",
      "DL1PD5881",
      "DL1PD4913",
      "DL1PD8820",
      "DL1PD8885",
      "DL51EV3021",
      "DL1PD4523",
      "DL1PD6368",
      "DL1PD6148",
      "DL51EV3166",
      "DL1PD5912",
      "DL1PD5971",
      "DL1PD4944",
      "DL51EV9971"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL51GD2631",
      "DL1PD6005",
      "DL51EV1766",
      "DL1PD8809",
      "DL51GD2862",
      "DL51EV3573",
      "DL1PD5376",
      "DL1PD6393",
      "DL51EV3103",
      "DL1PD6071",
      "DL1PD5340",
      "DL1PD7617",
      "DL1PD5946",
      "DL1PD8355",
      "DL1PD4749"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL51GD2653",
      "DL1PD5639",
      "DL1PD8114",
      "DL1PD5536",
      "DL1PD5927",
      "DL1PD4317",
      "DL1PD6010",
      "DL1PD5910",
      "DL1PD5983",
      "DL1PD8826",
      "DL1PD5515",
      "DL1PD5791",
      "DL1PD8560",
      "DL1PD8746",
      "DL1PD4814"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL1PD8941",
      "DL51GD2906",
      "DL1PD7528",
      "DL1PD7545",
      "DL1PD4368",
      "DL1PD5284",
      "DL1PD8198",
      "DL1PD4874",
      "DL1PD4600",
      "DL1PD6004",
      "DL1PD6164",
      "DL1PD9919",
      "DL1PD5229",
      "DL1PD5264",
      "DL1PD5738"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL1PD5110",
      "DL1PD4245",
      "DL1PD5959",
      "DL1PD4284",
      "DL1PD7557",
      "DL1PD5921",
      "DL51EV3850",
      "DL1PD6063",
      "DL1PD4926",
      "DL1PD6151",
      "DL1PD8760",
      "DL51GD3114",
      "DL51GD2851",
      "DL51GD2616",
      "DL1PE0131"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL51EV3014",
      "DL1PD8875",
      "DL1PD6409",
      "DL51GD2790",
      "DL51EV3948",
      "DL1PD9409",
      "DL1PD5914",
      "DL1PD4272",
      "DL51GD2205",
      "DL51GD2246",
      "DL1PD6683",
      "DL51GD4032",
      "DL51EV2595",
      "DL1PD5234",
      "DL1PD8259"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL51EV3910",
      "DL51EV0674",
      "DL1PD4604",
      "DL1PD5993",
      "DL1PD8958",
      "DL51GD2731",
      "DL1PD6163",
      "DL1PE0283",
      "DL1PD8421",
      "DL1PD8231",
      "DL1PD8318",
      "DL1PD9741",
      "DL51EV3125",
      "DL1PD5635",
      "DL1PD8184"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL51GD2179",
      "DL1PD5748",
      "DL1PD5025",
      "DL1PD4598",
      "DL51EV3781",
      "DL1PD4588",
      "DL51GD8516",
      "DL1PD8323",
      "DL1PD8319",
      "DL1PD4964",
      "DL51EV3690",
      "DL51GD2038",
      "DL1PD7933",
      "DL1PD5391",
      "DL1PD5943"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL1PD8854",
      "DL1PD8351",
      "DL1PD5753",
      "DL1PD7914",
      "DL1PD5005",
      "DL1PE0661",
      "DL1PD8973",
      "DL1PD8744",
      "DL1PD9967",
      "DL1PD4124",
      "DL51EV2034",
      "DL51EV2544",
      "DL1PD8251",
      "DL1PD8276",
      "DL1PD8632"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL51GD8600",
      "DL1PD9889",
      "DL1PD5186",
      "DL51GD2914",
      "DL51GD8993",
      "DL1PE0146",
      "DL51GD8523",
      "DL51GD2234",
      "DL51EV3746",
      "DL1PD5950",
      "DL1PD4656",
      "DL1PD8404",
      "DL51GD3953",
      "DL51EV3790",
      "DL51EV3104"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL1PD9582",
      "DL1PD5949",
      "DL51GD9003",
      "DL1PD5281",
      "DL1PD8889",
      "DL1PD8817",
      "DL51GD2323",
      "DL1PD8258",
      "DL51GD3329",
      "DL51EV9890",
      "DL51GD9161",
      "DL1PD9922",
      "DL1PD7534",
      "DL1PD9915",
      "DL51GD2937"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL1PD5312",
      "DL1PD8314",
      "DL1PD8769",
      "DL51GD2282",
      "DL51GD2991",
      "DL51EV1740",
      "DL1PD4358",
      "DL1PD4506",
      "DL1PD8006",
      "DL51EV3541",
      "DL1PD9458",
      "DL1PD8531",
      "DL1PD6088",
      "DL1PD8857",
      "DL1PD9058"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL51EV9907",
      "DL1PD8286",
      "DL51GD8908",
      "DL51GD2389",
      "DL1PD7650",
      "DL1PD8959",
      "DL51EV3883",
      "DL1PD8313",
      "DL51EV0143",
      "DL51EV2636",
      "DL1PE0691",
      "DL1PD4256",
      "DL1PD8228",
      "DL51GD3105",
      "DL1PD8898"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL51EV3537",
      "DL51EV3741",
      "DL1PD8849",
      "DL1PD9960",
      "DL1PD5313",
      "DL1PD4895",
      "DL1PD5342",
      "DL1PE0171",
      "DL1PD4102",
      "DL51GD8781",
      "DL1PD8522",
      "DL1PD8418",
      "DL1PD4780",
      "DL1PD5824",
      "DL1PD8796"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL1PD4659",
      "DL1PD8257",
      "DL1PD5153",
      "DL1PD7938",
      "DL1PD5720",
      "DL51GD2917",
      "DL51EV0469",
      "DL1PD9885",
      "DL51GD8549",
      "DL1PD6142",
      "DL51GD9049",
      "DL51EV3950",
      "DL51GD2544",
      "DL1PD8310",
      "DL51GD8701"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL51GD8924",
      "DL1PD8745",
      "DL1PD8190",
      "DL1PD5750",
      "DL51GD2611",
      "DL1PD8267",
      "DL1PD4671",
      "DL51GD3372",
      "DL1PD6806",
      "DL1PD4128",
      "DL1PD6036",
      "DL51GD9696",
      "DL51EV3324",
      "DL1PD4743",
      "DL1PD6014"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL51GD2249",
      "DL51GD9029",
      "DL51GD9093",
      "DL51EV3137",
      "DL1PD5009",
      "DL1PD9466",
      "DL1PE0361",
      "DL1PD9580",
      "DL51GD2566",
      "DL1PD9548",
      "DL51GD9622",
      "DL1PD9249",
      "DL1PD4663",
      "DL1PD9727",
      "DL1PD8552"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL51GD2643",
      "DL51EV3554",
      "DL1PD8846",
      "DL51GD2216",
      "DL1PD8208",
      "DL1PD4707",
      "DL51EV1865",
      "DL51GD8566",
      "DL1PD7928",
      "DL1PD5075",
      "DL1PD4227",
      "DL1PD8343",
      "DL1PD4859",
      "DL1PD8324",
      "DL1PD7981"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL51GD2197",
      "DL51EV9796",
      "DL1PD4126",
      "DL51GD2287",
      "DL1PD5203",
      "DL1PD4429",
      "DL1PD6834",
      "DL1PD8477",
      "DL1PD5017",
      "DL51GD3186",
      "DL51GD2250",
      "DL51GD2383",
      "DL51GD8681",
      "DL1PD5067",
      "DL1PD8924"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL51GD8963",
      "DL1PD8694",
      "DL1PD5968",
      "DL51EV0415",
      "DL1PD9527",
      "DL51GD3188",
      "DL51EV3001",
      "DL51GD8512",
      "DL1PD8174",
      "DL51GD2975",
      "DL51GD8791",
      "DL51EV3702",
      "DL51EV0451",
      "DL51EV1715",
      "DL1PD8364"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL1PD5259",
      "DL51GD2294",
      "DL51EV3112",
      "DL1PD8328",
      "DL51EV3143",
      "DL1PD6086",
      "DL51GD9040",
      "DL51EV3782",
      "DL1PD6724",
      "DL51GD8590",
      "DL1PD8775",
      "DL51GD9002",
      "DL1PD4347",
      "DL1PD8359",
      "DL1PD9788"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL1PD7542",
      "DL1PD4845",
      "DL51EV2559",
      "DL1PD9948",
      "DL1PD4982",
      "DL1PD6162",
      "DL1PD8247",
      "DL51GD3111",
      "DL1PD7396",
      "DL1PD8982",
      "DL1PD8709",
      "DL1PD7547",
      "DL1PD4973",
      "DL1PD8327",
      "DL1PD6033"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL1PD4867",
      "DL1PD8397",
      "DL1PD8204",
      "DL1PD4331",
      "DL1PD5375",
      "DL51EV8686",
      "DL51EV1966",
      "DL1PD7996",
      "DL51EV2519",
      "DL51EV1633",
      "DL1PD5952",
      "DL51GD2263",
      "DL51GD2662",
      "DL1PD4154",
      "DL1PD5787"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL51EV1104",
      "DL1PD6199",
      "DL51EV1631",
      "DL1PD8386",
      "DL1PD5951",
      "DL1PD5409",
      "DL1PD8315",
      "DL1PD5575",
      "DL51EV3567",
      "DL51EV3226",
      "DL51GD2548",
      "DL51GD9016",
      "DL1PD8425",
      "DL1PD7498",
      "DL1PD8417"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL51GD2123",
      "DL1PD8833",
      "DL1PD7552",
      "DL1PD5789",
      "DL1PD5331",
      "DL1PD8471",
      "DL1PD5735",
      "DL1PD7538",
      "DL51EV3078",
      "DL1PD7558",
      "DL1PD4683",
      "DL51GD2959",
      "DL51GD3246",
      "DL1PD7530",
      "DL1PD5937"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL1PD8950",
      "DL51GD2284",
      "DL1PD8876",
      "DL1PD8379",
      "DL1PD6379",
      "DL1PD5790",
      "DL1PD8811",
      "DL1PD5449",
      "DL1PD8825",
      "DL1PD8944",
      "DL1PD8284",
      "DL51GD2202",
      "DL1PD5302",
      "DL1PD5333",
      "DL1PD5934"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL1PD5583",
      "DL1PD4647",
      "DL1PD8972",
      "DL1PD6177",
      "DL1PD8836",
      "DL1PD5884",
      "DL1PD5941",
      "DL1PD8793",
      "DL1PD8579",
      "DL1PD8942",
      "DL1PD5906",
      "DL1PD5890",
      "DL1PD5678",
      "DL1PD5014",
      "DL1PD5146"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL1PD8573",
      "DL51EV2862",
      "DL1PD5916",
      "DL51GD3348",
      "DL51GD8594",
      "DL51EV1069",
      "DL51GD8622",
      "DL1PD5948",
      "DL51GD9275",
      "DL51EV0861",
      "DL51GD8584",
      "DL51EV9615",
      "DL51EV9765",
      "DL51GD8954",
      "DL51EV0957"
    ]
  },
  {
    "operation_date": "2026-11-26",
    "vehicle_list": [
      "DL1PD4290",
      "DL51EV9745",
      "DL51EV0952",
      "DL51GD3237",
      "DL51EV1061",
      "DL51GD8518",
      "DL1PD5734",
      "DL1PD5872"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL1PD4960",
      "DL1PD4844",
      "DL1PD4884",
      "DL1PD5174",
      "DL1PD4778",
      "DL1PD9486",
      "DL1PD5699",
      "DL51GD9565",
      "DL51EV0447",
      "DL51GD9663",
      "DL51GD9021",
      "DL51GD3221",
      "DL51GD2303",
      "DL51GD2991",
      "DL1PD5681"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL1PD7199",
      "DL1PD7950",
      "DL1PD8947",
      "DL1PD5984",
      "DL1PD5992",
      "DL1PD9942",
      "DL1PD6060",
      "DL1PD5704",
      "DL1PD4565",
      "DL1PD5761",
      "DL51GD4061",
      "DL1PD8958",
      "DL51EV0203",
      "DL1PD8955",
      "DL51EV1536"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL51EV3950",
      "DL51GD2321",
      "DL51GD2851",
      "DL1PD4188",
      "DL1PD5124",
      "DL1PD7484",
      "DL1PD4769",
      "DL1PD7214",
      "DL51GD2604",
      "DL1PD6016",
      "DL1PD5485",
      "DL51GD9757",
      "DL1PD8344",
      "DL1PD8288",
      "DL1PD8915"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL51EV3551",
      "DL1PD4986",
      "DL51GD9079",
      "DL1PD6044",
      "DL51EV3709",
      "DL1PD8313",
      "DL51EV0829",
      "DL51EV2523",
      "DL1PD6351",
      "DL51EV3172",
      "DL1PD8439",
      "DL1PD5404",
      "DL51GD2285",
      "DL51EV0816",
      "DL51GD9554"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL1PD8972",
      "DL1PD5112",
      "DL1PD5644",
      "DL1PD4588",
      "DL1PD5892",
      "DL1PD5705",
      "DL51EV9775",
      "DL51GD3132",
      "DL51GD2546",
      "DL51GD8993",
      "DL51EV9987",
      "DL51GD9529",
      "DL1PD4306",
      "DL1PD4878",
      "DL1PD8784"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL1PD9898",
      "DL51GD8935",
      "DL51GD9055",
      "DL51EV2505",
      "DL1PD5022",
      "DL51GD4210",
      "DL1PD4851",
      "DL1PD4856",
      "DL1PE0406",
      "DL1PD5126",
      "DL1PD6428",
      "DL1PD6796",
      "DL1PD8384",
      "DL51GD2268",
      "DL51GD3300"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL1PD6015",
      "DL1PD5886",
      "DL1PD8936",
      "DL1PD8236",
      "DL1PD5621",
      "DL1PD4842",
      "DL1PD5833",
      "DL1PD8318",
      "DL1PD9900",
      "DL1PD5514",
      "DL51EV3626",
      "DL51EV2076",
      "DL1PD8319",
      "DL1PD8271",
      "DL1PD5418"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL1PD5985",
      "DL51GD9031",
      "DL1PD5499",
      "DL1PD5907",
      "DL1PD5969",
      "DL1PD8315",
      "DL51EV3529",
      "DL1PD6943",
      "DL51EV0884",
      "DL1PD5515",
      "DL1PD6019",
      "DL1PD5995",
      "DL1PD8472",
      "DL51GD9003",
      "DL1PD6137"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL1PD8257",
      "DL1PD8455",
      "DL1PD8197",
      "DL51GD9659",
      "DL1PD4746",
      "DL1PD5479",
      "DL1PD8952",
      "DL51EV0674",
      "DL1PD6062",
      "DL51EV0830",
      "DL51GD2258",
      "DL1PD4803",
      "DL1PD4248",
      "DL1PD4251",
      "DL51GD8576"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL51EV9706",
      "DL1PD4984",
      "DL1PD8233",
      "DL1PD6053",
      "DL1PD5291",
      "DL1PD8833",
      "DL1PD5997",
      "DL1PD4612",
      "DL51GD2554",
      "DL1PD4950",
      "DL1PD7811",
      "DL1PD4788",
      "DL1PD5838",
      "DL51EV0231",
      "DL51GD8698"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL1PD5698",
      "DL1PD9058",
      "DL1PE0159",
      "DL51GD9047",
      "DL51EV3193",
      "DL1PD8940",
      "DL1PD8927",
      "DL1PD7015",
      "DL51GD9081",
      "DL1PD5614",
      "DL1PD6157",
      "DL1PD6046",
      "DL1PD4733",
      "DL1PD5640",
      "DL1PD8863"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL1PD5088",
      "DL1PD7354",
      "DL1PD7564",
      "DL51GD9042",
      "DL51GD8994",
      "DL1PD6028",
      "DL51GD9097",
      "DL1PD6378",
      "DL1PD6110",
      "DL51EV0438",
      "DL1PD7554",
      "DL1PD9259",
      "DL1PD5452",
      "DL1PD5938",
      "DL51EV3280"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL51GD2244",
      "DL1PE0152",
      "DL1PD6453",
      "DL1PD5157",
      "DL51EV3150",
      "DL1PD8369",
      "DL1PD5129",
      "DL51EV8686",
      "DL1PD5314",
      "DL1PD4603",
      "DL51GD2694",
      "DL51EV3796",
      "DL1PD8768",
      "DL1PD9820",
      "DL51GD2984"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL51EV3177",
      "DL1PD8241",
      "DL51GD8710",
      "DL51GD9291",
      "DL1PD7546",
      "DL51EV3746",
      "DL51GD8969",
      "DL1PD9514",
      "DL1PD5183",
      "DL1PD6113",
      "DL1PD7361",
      "DL51EV3562",
      "DL51GD2249",
      "DL51EV0895",
      "DL1PD5975"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL1PD9950",
      "DL1PD4968",
      "DL1PD8783",
      "DL51GD8525",
      "DL1PD5281",
      "DL1PD6116",
      "DL1PD4687",
      "DL1PD8815",
      "DL1PD8250",
      "DL51EV0408",
      "DL1PD4760",
      "DL1PD8563",
      "DL1PD5670",
      "DL51GD3348",
      "DL51GD2289"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL51EV8697",
      "DL51GD9093",
      "DL1PD8231",
      "DL1PD8885",
      "DL1PD5389",
      "DL1PD5686",
      "DL1PD4321",
      "DL1PD7192",
      "DL1PD6877",
      "DL1PD4663",
      "DL51GD3756",
      "DL1PD5272",
      "DL1PD4919",
      "DL1PD4369",
      "DL1PD9789"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL1PD4674",
      "DL1PD4602",
      "DL51EV9931",
      "DL1PD6043",
      "DL1PD8877",
      "DL1PD5695",
      "DL1PD6117",
      "DL1PD5573",
      "DL51GD2789",
      "DL51GD9059",
      "DL1PD5302",
      "DL51GD2910",
      "DL1PD7196",
      "DL51EV1622",
      "DL51EV2522"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL1PD6011",
      "DL1PD5236",
      "DL51GD9029",
      "DL1PD4712",
      "DL51EV0491",
      "DL1PD4277",
      "DL1PD7994",
      "DL1PD4353",
      "DL1PD5757",
      "DL51GD9678",
      "DL1PD5913",
      "DL1PE0510",
      "DL1PD5932",
      "DL1PD8405",
      "DL1PD5406"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL1PD5873",
      "DL51EV3552",
      "DL51GD8963",
      "DL1PD9493",
      "DL51GD3329",
      "DL1PD8810",
      "DL1PD5431",
      "DL1PD7945",
      "DL1PD5880",
      "DL1PD6030",
      "DL51EV3537",
      "DL1PD5929",
      "DL1PD5386",
      "DL1PD6125",
      "DL1PD5204"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL1PD6069",
      "DL1PD4352",
      "DL1PD8204",
      "DL51GD9284",
      "DL1PD8359",
      "DL1PD5325",
      "DL1PD4194",
      "DL1PD5943",
      "DL1PD8334",
      "DL51GD2578",
      "DL1PD4814",
      "DL51EV9642",
      "DL1PD7622",
      "DL1PD5132",
      "DL1PD5432"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL1PD5925",
      "DL1PD4882",
      "DL1PD5973",
      "DL1PD6358",
      "DL1PD9772",
      "DL1PD8290",
      "DL51GD9615",
      "DL51EV3645",
      "DL51GD2294",
      "DL1PD8817",
      "DL51GD8686",
      "DL1PD5496",
      "DL1PD5896",
      "DL51GD2966",
      "DL51EV3158"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL1PD6034",
      "DL1PD8445",
      "DL51GD8919",
      "DL1PD8296",
      "DL51EV2030",
      "DL1PD9412",
      "DL1PD8577",
      "DL1PD6128",
      "DL1PD6002",
      "DL1PD4256",
      "DL1PD4221",
      "DL51EV0851",
      "DL1PD4697",
      "DL1PD4648",
      "DL1PD5712"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL1PD9984",
      "DL1PD4561",
      "DL1PD6071",
      "DL1PD4816",
      "DL1PD5909",
      "DL1PD8244",
      "DL1PD8896",
      "DL1PD4716",
      "DL1PD8562",
      "DL1PD8836",
      "DL1PD8342",
      "DL51GD3349",
      "DL1PD8800",
      "DL1PD8285",
      "DL1PD6709"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL51EV9651",
      "DL51GD8409",
      "DL1PD4296",
      "DL51EV9796",
      "DL1PD5415",
      "DL1PD6050",
      "DL1PD5711",
      "DL51EV3157",
      "DL51EV3878",
      "DL1PD4706",
      "DL1PD4355",
      "DL1PD5041",
      "DL1PD6452",
      "DL51GD2643",
      "DL1PD6450"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL1PD8427",
      "DL1PD5151",
      "DL51GD3798",
      "DL51EV0614",
      "DL1PD8552",
      "DL51GD9799",
      "DL51GD2971",
      "DL1PD8195",
      "DL51EV1748",
      "DL51EV8634",
      "DL1PD4608",
      "DL51GD9206",
      "DL1PD5882",
      "DL51GD2313",
      "DL1PD8744"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL51EV3781",
      "DL1PD5696",
      "DL1PD4186",
      "DL51GD9062",
      "DL1PD4855",
      "DL1PD8046",
      "DL1PD9613",
      "DL1PD6017",
      "DL1PD6422",
      "DL1PD8754",
      "DL51EV3376",
      "DL1PD6129",
      "DL1PD4314",
      "DL1PD6020",
      "DL51GD9007"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL51EV3034",
      "DL1PD7885",
      "DL1PD8775",
      "DL1PD5247",
      "DL51GD3345",
      "DL1PD5154",
      "DL1PD9569",
      "DL51EV0298",
      "DL1PD4453",
      "DL1PD5330",
      "DL51GD8417",
      "DL51GD9012",
      "DL1PE0691",
      "DL1PD7984",
      "DL51GD2547"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL51EV1729",
      "DL51EV2043",
      "DL51GD9519",
      "DL1PD6708",
      "DL51GD8998",
      "DL51GD3996",
      "DL51EV0897",
      "DL1PD8240",
      "DL1PD8337",
      "DL51GD2202",
      "DL1PD9562",
      "DL1PD5649",
      "DL1PD8829",
      "DL1PD6021",
      "DL1PD9983"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL51GD3188",
      "DL1PD4749",
      "DL51GD9074",
      "DL1PD5025",
      "DL1PD5083",
      "DL51GD2383",
      "DL1PD4323",
      "DL1PD9656",
      "DL1PD4591",
      "DL51GD9060",
      "DL1PD8263",
      "DL1PD5381",
      "DL1PD9922",
      "DL1PD5900",
      "DL51EV1865"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL1PD9908",
      "DL1PD8193",
      "DL51GD9077",
      "DL1PD8362",
      "DL1PD9935",
      "DL1PD5445",
      "DL1PD5942",
      "DL51GD2857",
      "DL51GD2315",
      "DL51GD9696",
      "DL1PE0448",
      "DL51EV2525",
      "DL1PD8245",
      "DL1PD4284",
      "DL1PD4839"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL1PD5229",
      "DL1PD4463",
      "DL1PD7536",
      "DL1PD4346",
      "DL1PD9533",
      "DL1PD4594",
      "DL1PD7926",
      "DL51EV1871",
      "DL1PD5806",
      "DL1PD6037",
      "DL1PD8908",
      "DL1PD8730",
      "DL1PD5327",
      "DL1PD4197",
      "DL51GD9056"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL1PD8774",
      "DL1PD6067",
      "DL1PD5962",
      "DL1PD5728",
      "DL1PD4119",
      "DL1PD8215",
      "DL51GD9161",
      "DL51EV9761",
      "DL51GD9622",
      "DL1PD8253",
      "DL1PD8335",
      "DL1PD5137",
      "DL51GD8676",
      "DL1PD4139",
      "DL51GD3971"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL1PD8835",
      "DL1PD4661",
      "DL51EV3581",
      "DL51GD2216",
      "DL1PE0692",
      "DL51EV3119",
      "DL51GD8933",
      "DL51EV1600",
      "DL51GD2254",
      "DL51GD9096",
      "DL51GD8912",
      "DL1PD8252",
      "DL1PD6269",
      "DL1PD5908",
      "DL1PD5819"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL51GD2210",
      "DL51GD9094",
      "DL1PD8809",
      "DL1PD5349",
      "DL1PD7976",
      "DL1PD5536",
      "DL1PD5634",
      "DL1PD6752",
      "DL51GD2217",
      "DL1PD8304",
      "DL51GD9040",
      "DL1PD8413",
      "DL1PD5836",
      "DL1PD8944",
      "DL51EV9609"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL51GD8924",
      "DL51EV3062",
      "DL51EV0821",
      "DL1PD4638",
      "DL1PD8234",
      "DL1PD6003",
      "DL1PD4620",
      "DL51GD9063",
      "DL1PD5597",
      "DL1PD8750",
      "DL1PD6377",
      "DL51GD9672",
      "DL51GD8948",
      "DL51EV3245",
      "DL51GD8768"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL1PD8831",
      "DL51GD9002",
      "DL1PD5012",
      "DL1PD6038",
      "DL1PD4891",
      "DL51GD9013",
      "DL1PD4811",
      "DL1PD5376",
      "DL1PD4948",
      "DL51EV0212",
      "DL51GD2240",
      "DL1PD6107",
      "DL51GD2385",
      "DL51GD8972",
      "DL51EV3166"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL1PD6108",
      "DL1PD4129",
      "DL1PD6006",
      "DL1PD5395",
      "DL1PD6135",
      "DL1PD4633",
      "DL51GD9088",
      "DL51EV3690",
      "DL1PD5178",
      "DL1PD5949",
      "DL51EV0451",
      "DL1PD5278",
      "DL1PD5944",
      "DL51GD9057",
      "DL1PD4344"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL1PD8796",
      "DL1PD6693",
      "DL51GD9092",
      "DL1PD5091",
      "DL51GD9033",
      "DL1PD5336",
      "DL51GD9099",
      "DL1PD5144",
      "DL51GD9089",
      "DL1PD4489",
      "DL1PD6470",
      "DL51GD2908",
      "DL51GD8789",
      "DL51GD9610",
      "DL1PD6154"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL51GD2638",
      "DL51EV3209",
      "DL51GD9014",
      "DL1PD4989",
      "DL1PD9548",
      "DL1PD5338",
      "DL1PD4742",
      "DL51EV3792",
      "DL1PD4847",
      "DL1PD5462",
      "DL1PD6127",
      "DL1PD5470",
      "DL1PD8343",
      "DL51EV3790",
      "DL1PD6089"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL1PD5428",
      "DL51EV3196",
      "DL1PD5923",
      "DL1PD6270",
      "DL1PD5894",
      "DL1PD8949",
      "DL51EV2515",
      "DL1PD4872",
      "DL1PD5895",
      "DL1PD4581",
      "DL1PD7545",
      "DL1PD4630",
      "DL1PD8230",
      "DL51EV3541",
      "DL1PD7558"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL51EV1855",
      "DL1PD4330",
      "DL1PD8269",
      "DL1PD5461",
      "DL1PD6063",
      "DL1PD5660",
      "DL1PD5528",
      "DL1PD8320",
      "DL1PD4913",
      "DL51GD2944",
      "DL1PD7534",
      "DL51GD3226",
      "DL51GD8911",
      "DL1PD7528",
      "DL1PD8821"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL51EV9702",
      "DL51EV1762",
      "DL1PD5910",
      "DL1PD5885",
      "DL51GD2323",
      "DL1PD5912",
      "DL1PD5879",
      "DL1PD6008",
      "DL1PD5340",
      "DL1PD7981",
      "DL1PD6199",
      "DL51EV2517",
      "DL1PD8330",
      "DL1PD5933",
      "DL1PD7491"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL1PD4577",
      "DL1PD6101",
      "DL1PD6041",
      "DL1PD8739",
      "DL1PD4128",
      "DL1PD5952",
      "DL51GD2276",
      "DL1PD6134",
      "DL1PD8208",
      "DL51GD8467",
      "DL1PD7563",
      "DL1PD6368",
      "DL1PD6005",
      "DL1PD6801",
      "DL1PD5911"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL1PD8799",
      "DL1PD5978",
      "DL1PD9967",
      "DL1PD8802",
      "DL1PD7574",
      "DL1PD4747",
      "DL1PD8471",
      "DL1PD5488",
      "DL51GD2327",
      "DL51GD2653",
      "DL1PD8150",
      "DL1PD6059",
      "DL51EV1754",
      "DL1PD4926",
      "DL51EV3705"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL51EV1688",
      "DL51GD2959",
      "DL1PD4600",
      "DL1PD6068",
      "DL51GD3295",
      "DL1PD4683",
      "DL1PD8878",
      "DL51EV3747",
      "DL51EV3516",
      "DL1PD8499",
      "DL1PD5042",
      "DL1PD4280",
      "DL1PD4273",
      "DL1PD5927",
      "DL51GD8556"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL1PD8452",
      "DL1PD8805",
      "DL1PD4944",
      "DL1PD5998",
      "DL1PD5135",
      "DL1PD6166",
      "DL51GD8597",
      "DL1PD6136",
      "DL1PD8939",
      "DL1PD4319",
      "DL1PD4340",
      "DL1PD5941",
      "DL1PD5106",
      "DL1PD5146",
      "DL1PD7514"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL1PD8407",
      "DL1PD6123",
      "DL1PD6168",
      "DL1PD6848",
      "DL1PD5918",
      "DL1PD5924",
      "DL1PD7544",
      "DL1PD5638",
      "DL1PD7915",
      "DL1PD5868",
      "DL1PD5468",
      "DL51GD2790",
      "DL1PD7226",
      "DL1PD4302",
      "DL1PD9897"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL1PD6417",
      "DL51GD4264",
      "DL1PD8297",
      "DL51EV3122",
      "DL1PD5667",
      "DL1PD5189",
      "DL51GD2253",
      "DL51GD3114",
      "DL1PD8961",
      "DL51EV3553",
      "DL51EV3165",
      "DL1PD9978",
      "DL1PD4632",
      "DL1PD8333",
      "DL1PD5064"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL1PD6151",
      "DL1PD6683",
      "DL1PD4604",
      "DL1PD6163",
      "DL1PD5172",
      "DL1PD5234",
      "DL1PD5914",
      "DL1PD7552",
      "DL1PD5920",
      "DL51GD2293",
      "DL51EV3188",
      "DL1PD7502",
      "DL1PD4598",
      "DL51GD8516",
      "DL1PD5421"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL1PD4863",
      "DL51GD2345",
      "DL1PD5735",
      "DL51EV3745",
      "DL1PD5136",
      "DL51EV3046",
      "DL1PD8323",
      "DL1PD7547",
      "DL51GD9044",
      "DL1PD8279",
      "DL1PD4665",
      "DL1PD6061",
      "DL1PD5616",
      "DL1PD8351",
      "DL1PD6178"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL1PD8259",
      "DL51GD2373",
      "DL1PD7938",
      "DL1PD6712",
      "DL1PD8356",
      "DL1PE0661",
      "DL1PD8959",
      "DL1PD5391",
      "DL51GD8692",
      "DL51GD2914",
      "DL51EV3016",
      "DL51EV2586",
      "DL51EV3741",
      "DL1PD8289",
      "DL1PD5939"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL51GD8600",
      "DL1PD8189",
      "DL1PD4623",
      "DL1PD8392",
      "DL1PD4676",
      "DL51GD8541",
      "DL51EV3702",
      "DL51EV3549",
      "DL1PD5361",
      "DL51GD8942",
      "DL1PE0540",
      "DL1PE0139",
      "DL1PD8742",
      "DL1PE0147",
      "DL1PD9607"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL1PD9741",
      "DL51GD8549",
      "DL1PD8293",
      "DL1PD7650",
      "DL51GD2245",
      "DL51EV3343",
      "DL51GD8615",
      "DL1PD9625",
      "DL1PD6091",
      "DL1PD9698",
      "DL1PD7700",
      "DL1PD6442",
      "DL51GD2038",
      "DL1PD4952",
      "DL51GD9053"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL51GD2518",
      "DL1PD5074",
      "DL51GD8535",
      "DL1PD5192",
      "DL51EV1973",
      "DL1PD8307",
      "DL51GD2969",
      "DL1PD8238",
      "DL51GD8908",
      "DL1PD8353",
      "DL51GD4205",
      "DL1PD5312",
      "DL1PD8136",
      "DL1PD8332",
      "DL1PD8077"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL1PD8670",
      "DL1PD5734",
      "DL51EV1879",
      "DL51GD2363",
      "DL51GD2757",
      "DL1PD6022",
      "DL51GD2332",
      "DL1PD8262",
      "DL1PD8425",
      "DL1PD4506",
      "DL1PD4315",
      "DL51GD2825",
      "DL51EV9971",
      "DL51GD8741",
      "DL1PD4934"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL1PE0635",
      "DL1PE0188",
      "DL51EV3190",
      "DL1PD9870",
      "DL51GD2690",
      "DL51GD8412",
      "DL1PD7538",
      "DL51GD9009",
      "DL51GD2226",
      "DL1PD5313",
      "DL1PD5951",
      "DL1PD6074",
      "DL1PE0109",
      "DL1PD8778",
      "DL51GD9084"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL1PD8366",
      "DL1PD7942",
      "DL1PD8180",
      "DL51EV0493",
      "DL1PD6064",
      "DL1PD4859",
      "DL1PD7459",
      "DL1PD8209",
      "DL51GD3365",
      "DL51GD2299",
      "DL1PD4673",
      "DL51GD2937",
      "DL51EV1800",
      "DL1PD4274",
      "DL1PD4245"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL51EV3358",
      "DL1PD8418",
      "DL1PD5133",
      "DL51GD3106",
      "DL51GD9726",
      "DL1PD9666",
      "DL1PD6004",
      "DL1PD8207",
      "DL1PD8280",
      "DL1PD8448",
      "DL1PD4161",
      "DL1PD8379",
      "DL1PD9542",
      "DL1PD5153",
      "DL1PD8246"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL51EV2058",
      "DL1PD5816",
      "DL1PD9980",
      "DL1PD5857",
      "DL1PD9267",
      "DL1PD8184",
      "DL51EV0154",
      "DL1PD8202",
      "DL1PD4895",
      "DL1PD8375",
      "DL51GD3757",
      "DL1PD4429",
      "DL1PD8363",
      "DL1PD5009",
      "DL1PD8426"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL51GD4074",
      "DL1PD5786",
      "DL1PD9715",
      "DL1PD9535",
      "DL51GD2979",
      "DL1PD9384",
      "DL51GD2611",
      "DL51EV9810",
      "DL1PD6174",
      "DL1PD4166",
      "DL1PD7937",
      "DL51GD2263",
      "DL51GD2520",
      "DL1PD7920",
      "DL1PD8243"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL51GD3959",
      "DL1PD4836",
      "DL1PD8781",
      "DL51GD9075",
      "DL51GD8672",
      "DL51GD9017",
      "DL51EV2662",
      "DL1PD4345",
      "DL1PD5203",
      "DL51GD8664",
      "DL1PD7400",
      "DL51GD8413",
      "DL1PD7958",
      "DL51GD2297",
      "DL51EV3263"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL51EV0184",
      "DL1PD8235",
      "DL51EV3082",
      "DL1PD8094",
      "DL51GD2635",
      "DL1PD7946",
      "DL51EV3910",
      "DL51GD8905",
      "DL51EV3170",
      "DL1PD8247",
      "DL51EV0698",
      "DL1PD8300",
      "DL51GD9032",
      "DL1PD4982",
      "DL1PD8361"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL51GD2931",
      "DL51EV2527",
      "DL1PD7487",
      "DL51GD3260",
      "DL1PD5657",
      "DL1PD5061",
      "DL1PD8895",
      "DL1PD7542",
      "DL51GD2235",
      "DL51GD2691",
      "DL1PD8846",
      "DL51GD2599",
      "DL51EV2514",
      "DL51GD2521",
      "DL1PD5018"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL51EV1785",
      "DL51GD2987",
      "DL1PD8213",
      "DL51GD8936",
      "DL1PD7778",
      "DL1PD5802",
      "DL1PD5342",
      "DL1PD7595",
      "DL1PD7034",
      "DL51EV9875",
      "DL1PD9552",
      "DL51GD8411",
      "DL1PD4973",
      "DL51EV3179",
      "DL1PD6872"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL51GD8479",
      "DL51EV3737",
      "DL51GD9231",
      "DL51EV3051",
      "DL1PD6051",
      "DL1PD5888",
      "DL1PD6395",
      "DL51GD3142",
      "DL1PD5899",
      "DL51GD2504",
      "DL1PD8367",
      "DL1PD9847",
      "DL1PD5905",
      "DL1PD4203",
      "DL1PD8270"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL1PD5781",
      "DL1PD7530",
      "DL51GD3701",
      "DL51GD2631",
      "DL1PD5893",
      "DL1PD4485",
      "DL1PD4647",
      "DL1PD7526",
      "DL51EV3940",
      "DL1PD5872",
      "DL1PD8979",
      "DL51GD1496",
      "DL1PD5974",
      "DL51GD2219",
      "DL1PD9506"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL51GD2218",
      "DL1PD4525",
      "DL1PD8360",
      "DL1PD6126",
      "DL1PD5810",
      "DL1PD5926",
      "DL51GD3148",
      "DL1PD7617",
      "DL1PD8302",
      "DL51GD3130",
      "DL1PD5935",
      "DL1PD5095",
      "DL1PD5643",
      "DL51EV2565",
      "DL1PD4904"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL51EV3080",
      "DL1PD6104",
      "DL1PD5936",
      "DL1PD5034",
      "DL1PD8414",
      "DL1PD5595",
      "DL1PD8816",
      "DL1PD5100",
      "DL51GD2016",
      "DL1PD8140",
      "DL1PD5068",
      "DL1PD5256",
      "DL1PD5706",
      "DL1PD8488",
      "DL1PD5363"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL1PD5607",
      "DL1PD5584",
      "DL1PD5075",
      "DL51EV3751",
      "DL51EV9738",
      "DL51GD9295",
      "DL1PD5171",
      "DL1PD5765",
      "DL1PD8412",
      "DL1PD5963",
      "DL51EV1825",
      "DL51GD8521",
      "DL51EV9615",
      "DL51EV9755",
      "DL51GD8530"
    ]
  },
  {
    "operation_date": "2026-11-27",
    "vehicle_list": [
      "DL51EV2557",
      "DL51EV1814",
      "DL51GD8728",
      "DL1PD6718",
      "DL51GD3387",
      "DL51EV3195",
      "DL51GD8945",
      "DL51GD3241",
      "DL51EV9734",
      "DL1PD5169",
      "DL1PD4301",
      "DL51GD8903"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL1PD4960",
      "DL1PD4844",
      "DL1PD4884",
      "DL1PD4856",
      "DL1PD4778",
      "DL51GD3221",
      "DL51EV0884",
      "DL1PD5699",
      "DL1PD9772",
      "DL51GD2303",
      "DL51GD2991",
      "DL1PD5761",
      "DL1PD5992",
      "DL51EV0408",
      "DL1PD5067"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL51GD9659",
      "DL51GD9576",
      "DL1PD9950",
      "DL51EV3177",
      "DL51GD4061",
      "DL1PD8755",
      "DL1PD5418",
      "DL1PD6060",
      "DL1PD6016",
      "DL51EV2041",
      "DL1PD5124",
      "DL1PD8344",
      "DL51GD9529",
      "DL1PD6351",
      "DL51GD9003"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL51EV1724",
      "DL51GD9554",
      "DL1PD8313",
      "DL51GD2979",
      "DL51GD2389",
      "DL1PD8973",
      "DL1PD5704",
      "DL1PD4986",
      "DL1PD8276",
      "DL1PD7491",
      "DL1PD4188",
      "DL1PD5231",
      "DL51GD9079",
      "DL51GD2285",
      "DL1PD5076"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL51GD9663",
      "DL51GD2604",
      "DL51EV3790",
      "DL51EV2525",
      "DL51GD9565",
      "DL1PD4842",
      "DL51EV0816",
      "DL1PD5981",
      "DL1PD5705",
      "DL51GD9044",
      "DL1PD4588",
      "DL51EV2585",
      "DL1PD9880",
      "DL1PD7953",
      "DL51GD2544"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL51GD3132",
      "DL51GD8903",
      "DL1PD6044",
      "DL1PD5468",
      "DL1PD4306",
      "DL51EV3715",
      "DL1PD4851",
      "DL1PD5886",
      "DL1PD4628",
      "DL51EV9987",
      "DL1PD8378",
      "DL1PD5644",
      "DL1PD7354",
      "DL51GD9799",
      "DL1PD6126"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL51GD4210",
      "DL1PD8376",
      "DL1PD5892",
      "DL1PD6019",
      "DL1PD8443",
      "DL1PD5984",
      "DL1PD8612",
      "DL51GD8935",
      "DL1PD6015",
      "DL1PD8773",
      "DL1PD6943",
      "DL51GD2518",
      "DL1PD8864",
      "DL1PD8459",
      "DL1PD5112"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL51GD9031",
      "DL1PD5864",
      "DL1PD5431",
      "DL1PD5995",
      "DL1PD5765",
      "DL1PD5668",
      "DL51EV9707",
      "DL1PD5126",
      "DL1PD4565",
      "DL51GD9059",
      "DL1PD6025",
      "DL1PD5514",
      "DL51GD9081",
      "DL51EV3013",
      "DL1PD8319"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL1PD5515",
      "DL1PD5621",
      "DL51EV3539",
      "DL1PD8257",
      "DL1PD4612",
      "DL1PD8956",
      "DL1PD6062",
      "DL1PD5098",
      "DL1PD4832",
      "DL1PD8204",
      "DL1PD5997",
      "DL1PD8377",
      "DL1PD5291",
      "DL1PD5157",
      "DL51EV0895"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL1PD6442",
      "DL1PD6051",
      "DL51EV4173",
      "DL1PD4803",
      "DL51GD3260",
      "DL51GD9047",
      "DL1PD5025",
      "DL1PD4248",
      "DL51GD9099",
      "DL1PD5698",
      "DL1PD8455",
      "DL51GD9033",
      "DL1PD5985",
      "DL51GD2258",
      "DL51GD2554"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL1PD4251",
      "DL1PD5974",
      "DL1PD8333",
      "DL1PD8279",
      "DL1PD4280",
      "DL1PD6428",
      "DL51GD8763",
      "DL51GD8909",
      "DL51GD9519",
      "DL1PD4984",
      "DL1PD5452",
      "DL1PD8952",
      "DL1PD4733",
      "DL1PD7811",
      "DL51EV3796"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL51GD9060",
      "DL51GD4232",
      "DL1PD9891",
      "DL51EV0438",
      "DL1PD5499",
      "DL1PD5614",
      "DL51EV1536",
      "DL1PD6046",
      "DL1PE0159",
      "DL51EV3384",
      "DL51GD8994",
      "DL1PD6136",
      "DL51GD2694",
      "DL1PD7650",
      "DL1PD6746"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL1PD6158",
      "DL1PD8369",
      "DL1PD6378",
      "DL1PD8253",
      "DL1PD6079",
      "DL1PD5640",
      "DL1PD6453",
      "DL51GD9206",
      "DL51EV0274",
      "DL1PE0102",
      "DL1PD4950",
      "DL51EV1753",
      "DL1PD8230",
      "DL1PE0198",
      "DL51GD9097"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL1PD8270",
      "DL51GD8969",
      "DL1PD5943",
      "DL1PD4685",
      "DL1PD5975",
      "DL51GD2984",
      "DL51EV3570",
      "DL1PD6011",
      "DL1PD4674",
      "DL1PD8696",
      "DL1PD5896",
      "DL51GD9757",
      "DL1PD4603",
      "DL1PD8184",
      "DL51EV9087"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL1PD6117",
      "DL1PD8466",
      "DL51GD8933",
      "DL1PD4663",
      "DL1PD9908",
      "DL1PD4687",
      "DL1PD6125",
      "DL51GD8525",
      "DL51EV3788",
      "DL1PD5437",
      "DL51EV0851",
      "DL1PD6043",
      "DL1PD5236",
      "DL51GD9017",
      "DL51EV3156"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL1PD6053",
      "DL51EV9773",
      "DL51GD2289",
      "DL1PD5056",
      "DL1PD6028",
      "DL1PD5272",
      "DL1PD5573",
      "DL1PD5695",
      "DL51GD2249",
      "DL51EV1722",
      "DL1PD6065",
      "DL1PD4648",
      "DL1PD6877",
      "DL1PD8222",
      "DL51EV3179"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL51EV0447",
      "DL1PD5757",
      "DL51GD9088",
      "DL1PD5204",
      "DL51GD2642",
      "DL1PD4968",
      "DL1PD5750",
      "DL1PD8579",
      "DL1PD5670",
      "DL1PD5932",
      "DL1PD8287",
      "DL1PD5880",
      "DL1PE0489",
      "DL51GD2910",
      "DL1PD6157"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL51GD2148",
      "DL51EV3590",
      "DL1PD4510",
      "DL1PD5132",
      "DL51GD8686",
      "DL1PD5302",
      "DL1PD5406",
      "DL1PD4330",
      "DL1PD4760",
      "DL51GD2315",
      "DL51EV0231",
      "DL1PD6030",
      "DL1PD4944",
      "DL51GD9622",
      "DL1PD4321"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL1PD5389",
      "DL51EV2522",
      "DL1PD8379",
      "DL1PD6113",
      "DL51GD9092",
      "DL1PD8212",
      "DL1PD4716",
      "DL1PD4853",
      "DL1PD5711",
      "DL1PD4183",
      "DL1PD4712",
      "DL51GD9029",
      "DL1PD8353",
      "DL1PD8321",
      "DL51GD9284"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL51EV8685",
      "DL1PD8878",
      "DL1PE0239",
      "DL1PD5917",
      "DL1PD6470",
      "DL1PD7915",
      "DL1PD8240",
      "DL1PD7994",
      "DL1PD4561",
      "DL1PD8316",
      "DL1PD5881",
      "DL1PD4368",
      "DL51GD9025",
      "DL51GD3756",
      "DL51EV3851"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL51GD8681",
      "DL1PD4855",
      "DL1PD6358",
      "DL1PD9542",
      "DL1PD8290",
      "DL1PD8247",
      "DL1PD9625",
      "DL1PD9949",
      "DL1PD5151",
      "DL1PD4608",
      "DL51GD2239",
      "DL1PD5712",
      "DL51GD2966",
      "DL1PD4882",
      "DL1PD6071"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL1PD6034",
      "DL1PD4816",
      "DL1PD7554",
      "DL1PD5281",
      "DL1PD5325",
      "DL51GD3226",
      "DL1PD6128",
      "DL51EV3190",
      "DL1PD5140",
      "DL1PD6219",
      "DL1PD4256",
      "DL51GD4237",
      "DL1PD6452",
      "DL1PD6199",
      "DL51EV9746"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL51EV3596",
      "DL1PD4581",
      "DL1PD5496",
      "DL1PD4697",
      "DL51EV2076",
      "DL1PD4186",
      "DL1PD8522",
      "DL1PD8195",
      "DL1PD8714",
      "DL51EV9947",
      "DL51GD3349",
      "DL1PD6450",
      "DL51GD2250",
      "DL1PD5432",
      "DL1PD5415"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL51GD9021",
      "DL1PD8137",
      "DL1PD8855",
      "DL1PD4993",
      "DL51EV3377",
      "DL51EV3745",
      "DL1PD5696",
      "DL1PD6129",
      "DL1PD5909",
      "DL1PD4706",
      "DL1PD5247",
      "DL1PD9582",
      "DL51EV3705",
      "DL51GD2282",
      "DL1PD5882"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL51GD8551",
      "DL1PD8312",
      "DL1PD8361",
      "DL51EV0491",
      "DL1PD6006",
      "DL1PD5381",
      "DL1PD8725",
      "DL51GD9055",
      "DL51GD3188",
      "DL1PD4747",
      "DL1PD4989",
      "DL51GD3369",
      "DL51GD9007",
      "DL1PD5154",
      "DL1PD4841"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL1PD5634",
      "DL51EV3107",
      "DL1PD4221",
      "DL1PD8208",
      "DL51EV0123",
      "DL1PD4284",
      "DL1PD6002",
      "DL1PD5836",
      "DL1PD7923",
      "DL1PD8202",
      "DL1PD6069",
      "DL51GD9089",
      "DL1PD9560",
      "DL1PD6017",
      "DL51GD9610"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL51GD2906",
      "DL1PD4839",
      "DL1PD8178",
      "DL1PD5942",
      "DL51GD9084",
      "DL1PD5338",
      "DL51GD8417",
      "DL1PD7981",
      "DL1PD8320",
      "DL1PD4315",
      "DL51EV1760",
      "DL1PD5336",
      "DL51EV3034",
      "DL51GD8919",
      "DL1PD8340"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL1PD4141",
      "DL51GD8993",
      "DL1PD5017",
      "DL1PD7486",
      "DL1PD4847",
      "DL1PD4753",
      "DL1PD8225",
      "DL51GD9009",
      "DL1PD9656",
      "DL51EV0830",
      "DL1PD5461",
      "DL1PD4355",
      "DL51GD9074",
      "DL1PD4346",
      "DL51EV3574"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL51GD9096",
      "DL51EV2552",
      "DL1PD8315",
      "DL51GD9696",
      "DL1PD5161",
      "DL1PD4594",
      "DL1PD6014",
      "DL51GD2235",
      "DL51GD9062",
      "DL1PD4743",
      "DL1PD5012",
      "DL1PD8185",
      "DL1PD6134",
      "DL1PD5462",
      "DL1PD9926"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL1PD7528",
      "DL1PD7983",
      "DL51EV3185",
      "DL1PD6101",
      "DL1PD6048",
      "DL1PD5162",
      "DL51EV0520",
      "DL1PD6067",
      "DL1PD6137",
      "DL1PD8273",
      "DL1PD8857",
      "DL1PD9484",
      "DL1PD4591",
      "DL51GD9596",
      "DL1PD7542"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL1PD5470",
      "DL51GD8498",
      "DL1PD5083",
      "DL51GD4100",
      "DL51GD2857",
      "DL1PD8362",
      "DL51EV0298",
      "DL1PD4344",
      "DL1PD4194",
      "DL1PD5649",
      "DL51GD8942",
      "DL51GD3115",
      "DL1PD7361",
      "DL1PD8210",
      "DL1PD4661"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL51GD2221",
      "DL51EV3062",
      "DL1PD6107",
      "DL1PD7545",
      "DL51EV1706",
      "DL1PD6848",
      "DL1PD5923",
      "DL51GD9042",
      "DL1PD5428",
      "DL51EV2501",
      "DL1PD5908",
      "DL51GD2243",
      "DL1PD6020",
      "DL1PD5810",
      "DL1PD4301"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL1PD9545",
      "DL1PD6021",
      "DL1PD9961",
      "DL1PD5445",
      "DL1PD7533",
      "DL51GD9672",
      "DL1PD8628",
      "DL51GD8412",
      "DL1PD6050",
      "DL1PD5088",
      "DL1PD5474",
      "DL1PD5135",
      "DL1PD9954",
      "DL1PD7622",
      "DL1PD7908"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL1PD6154",
      "DL1PD4463",
      "DL51GD9726",
      "DL1PD7926",
      "DL1PD6100",
      "DL1PD4814",
      "DL1PD5681",
      "DL1PD6037",
      "DL51GD9094",
      "DL1PD5293",
      "DL51EV3245",
      "DL1PD4872",
      "DL51GD8467",
      "DL1PD8328",
      "DL51EV0829"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL1PD7557",
      "DL51GD8948",
      "DL1PD8467",
      "DL1PD5327",
      "DL51GD8963",
      "DL51EV3702",
      "DL51GD9014",
      "DL51GD2278",
      "DL51EV2043",
      "DL1PD4197",
      "DL1PD6038",
      "DL1PD4638",
      "DL1PD8311",
      "DL51EV9755",
      "DL1PD5137"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL51GD8588",
      "DL51EV3344",
      "DL1PD8235",
      "DL1PD4788",
      "DL1PD4891",
      "DL51EV0897",
      "DL1PD8331",
      "DL1PD4811",
      "DL1PD7942",
      "DL51GD9161",
      "DL51GD2385",
      "DL51GD8972",
      "DL1PD6269",
      "DL1PD6135",
      "DL51EV3701"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL51GD9056",
      "DL1PD6108",
      "DL51EV3782",
      "DL1PD5856",
      "DL1PD6168",
      "DL1PD5349",
      "DL1PD4453",
      "DL1PD5315",
      "DL51EV0821",
      "DL51GD2547",
      "DL51GD8924",
      "DL51EV2534",
      "DL51GD9032",
      "DL1PD5871",
      "DL51EV0212"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL51EV0203",
      "DL1PD4129",
      "DL1PD4633",
      "DL1PD5278",
      "DL1PD8360",
      "DL51GD2908",
      "DL1PD5395",
      "DL1PD7870",
      "DL1PD8064",
      "DL1PD4377",
      "DL1PD8250",
      "DL1PD8920",
      "DL51EV3645",
      "DL1PD4602",
      "DL51GD8615"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL1PD7578",
      "DL1PD5737",
      "DL1PD5888",
      "DL1PD5178",
      "DL1PD5941",
      "DL51GD2277",
      "DL1PD8366",
      "DL1PD8364",
      "DL1PD5833",
      "DL1PD5488",
      "DL51GD9077",
      "DL51EV3209",
      "DL1PD4742",
      "DL51EV3741",
      "DL1PD7534"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL1PD6089",
      "DL1PD9935",
      "DL1PD9501",
      "DL1PD5233",
      "DL1PD5229",
      "DL51GD8789",
      "DL1PD7544",
      "DL1PD6270",
      "DL51EV4118",
      "DL1PD5910",
      "DL51GD2283",
      "DL1PD6041",
      "DL51EV1763",
      "DL1PD5895",
      "DL1PD5183"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL1PD6681",
      "DL1PD5101",
      "DL51GD2280",
      "DL1PD9922",
      "DL51GD2214",
      "DL51EV1600",
      "DL1PD6008",
      "DL51GD9615",
      "DL1PD4489",
      "DL51GD2959",
      "DL1PD5905",
      "DL1PD6393",
      "DL1PD8336",
      "DL51EV1814",
      "DL1PD4577"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL1PD5912",
      "DL51GD2635",
      "DL1PD5879",
      "DL1PD4913",
      "DL1PD4965",
      "DL1PD6042",
      "DL51GD3134",
      "DL51EV1688",
      "DL1PD6368",
      "DL1PD4793",
      "DL51GD2631",
      "DL1PD7558",
      "DL1PD6422",
      "DL1PD5376",
      "DL1PD5536"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL1PD7574",
      "DL1PD5952",
      "DL51GD2332",
      "DL1PD8343",
      "DL1PD5958",
      "DL1PD8252",
      "DL51GD2255",
      "DL1PD6005",
      "DL1PD4352",
      "DL1PD5944",
      "DL1PD5951",
      "DL1PD4325",
      "DL1PD5607",
      "DL1PD4919",
      "DL51GD2653"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL1PD5883",
      "DL1PD5110",
      "DL1PD5190",
      "DL1PD5894",
      "DL1PD4267",
      "DL1PD4749",
      "DL1PD5330",
      "DL1PD5959",
      "DL1PD5915",
      "DL1PD4948",
      "DL1PD6110",
      "DL1PD5977",
      "DL1PD8429",
      "DL1PD5323",
      "DL1PD7501"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL1PD6144",
      "DL1PD5935",
      "DL1PD5660",
      "DL1PD5276",
      "DL1PD5485",
      "DL1PD7514",
      "DL1PD5821",
      "DL51GD3146",
      "DL1PD5940",
      "DL1PD6151",
      "DL1PD8750",
      "DL1PD4639",
      "DL1PD5743",
      "DL1PD5933",
      "DL1PD9468"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL1PD9900",
      "DL1PD4885",
      "DL1PD5667",
      "DL1PD5914",
      "DL51EV1792",
      "DL51GD3953",
      "DL1PE0276",
      "DL1PD4479",
      "DL1PD8550",
      "DL1PD7547",
      "DL1PD7499",
      "DL1PD5760",
      "DL1PD4604",
      "DL51EV3747",
      "DL1PD8323"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL1PD8397",
      "DL1PD6446",
      "DL1PD5588",
      "DL51EV3104",
      "DL51GD8998",
      "DL1PD8392",
      "DL1PD9659",
      "DL51EV3334",
      "DL51GD2345",
      "DL51GD2862",
      "DL1PD5673",
      "DL1PD6061",
      "DL51EV9752",
      "DL1PD4665",
      "DL1PD4598"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL51GD2179",
      "DL1PD7546",
      "DL1PD6379",
      "DL1PD8709",
      "DL51EV0674",
      "DL1PD5728",
      "DL1PD5617",
      "DL1PE0661",
      "DL1PD8267",
      "DL51GD8692",
      "DL1PD5904",
      "DL51EV3723",
      "DL51GD3303",
      "DL1PD5391",
      "DL1PD6164"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL1PD4623",
      "DL51EV2058",
      "DL51GD8700",
      "DL51GD2197",
      "DL1PD7954",
      "DL1PD8902",
      "DL1PD5014",
      "DL51GD8600",
      "DL51GD2245",
      "DL51EV1926",
      "DL1PD6070",
      "DL51GD8954",
      "DL1PD6162",
      "DL51GD8523",
      "DL1PD8180"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL1PE0117",
      "DL1PD7938",
      "DL1PD5218",
      "DL1PD8445",
      "DL1PD8437",
      "DL1PD7700",
      "DL1PD6166",
      "DL51GD2376",
      "DL1PD9580",
      "DL1PD4863",
      "DL1PD5022",
      "DL51EV3555",
      "DL51GD8664",
      "DL1PD5095",
      "DL51GD8535"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL51EV3307",
      "DL1PD8357",
      "DL51GD2323",
      "DL1PD8421",
      "DL51EV1543",
      "DL51EV3581",
      "DL51GD4205",
      "DL1PD9729",
      "DL51GD9063",
      "DL51GD9678",
      "DL51EV8634",
      "DL1PD4756",
      "DL1PD9968",
      "DL51GD8726",
      "DL1PD4659"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL1PD8207",
      "DL1PD4611",
      "DL1PD9868",
      "DL51GD9057",
      "DL51EV3021",
      "DL1PD5308",
      "DL1PD8778",
      "DL51GD2534",
      "DL51EV3119",
      "DL1PD8026",
      "DL1PD8300",
      "DL51GD9013",
      "DL1PD8258",
      "DL1PD4085",
      "DL1PD8757"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL51EV3171",
      "DL1PD8436",
      "DL1PD8342",
      "DL1PD6174",
      "DL1PD8959",
      "DL51EV3175",
      "DL1PD5949",
      "DL1PD8191",
      "DL1PE0134",
      "DL1PD8306",
      "DL1PD8350",
      "DL1PE0635",
      "DL1PD8182",
      "DL1PD4981",
      "DL51GD3400"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL1PE0182",
      "DL1PD4859",
      "DL51EV3737",
      "DL1PD8781",
      "DL51GD9068",
      "DL1PD8152",
      "DL1PD5385",
      "DL51GD3114",
      "DL1PD4245",
      "DL51EV0929",
      "DL51GD2944",
      "DL1PD5816",
      "DL1PD5741",
      "DL1PD6784",
      "DL1PD8304"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL1PD5313",
      "DL1PD8354",
      "DL1PD8368",
      "DL1PD8417",
      "DL1PD7885",
      "DL1PD5907",
      "DL51EV1614",
      "DL51GD2327",
      "DL51GD2216",
      "DL51EV2565",
      "DL1PE0485",
      "DL51GD8549",
      "DL51GD2987",
      "DL1PD4182",
      "DL1PD5133"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL1PD4314",
      "DL1PD8874",
      "DL1PD8401",
      "DL51GD2260",
      "DL1PD4580",
      "DL1PD6377",
      "DL51GD2217",
      "DL1PD5068",
      "DL51EV3714",
      "DL1PD6116",
      "DL1PD6040",
      "DL51GD2917",
      "DL1PD7211",
      "DL1PD4668",
      "DL1PE0510"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL1PE0109",
      "DL51EV2512",
      "DL1PD8159",
      "DL1PD5686",
      "DL1PD4723",
      "DL1PD8471",
      "DL1PD8280",
      "DL1PD9096",
      "DL51EV3764",
      "DL51EV0451",
      "DL51EV0143",
      "DL51EV2018",
      "DL1PD8375",
      "DL1PD9570",
      "DL51GD2219"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL1PD7920",
      "DL51EV3319",
      "DL51GD8512",
      "DL1PD8299",
      "DL1PD9965",
      "DL1PD4429",
      "DL1PD8324",
      "DL51EV2022",
      "DL51EV2531",
      "DL51EV3220",
      "DL1PD4895",
      "DL1PD7936",
      "DL1PD4347",
      "DL1PD9679",
      "DL1PD6075"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL1PD7530",
      "DL51GD2211",
      "DL1PD4718",
      "DL1PD7898",
      "DL51EV3708",
      "DL1PD7958",
      "DL1PD4618",
      "DL1PD6178",
      "DL1PD4630",
      "DL51GD9002",
      "DL51GD2226",
      "DL1PD8675",
      "DL1PD6834",
      "DL1PD8297",
      "DL1PD4746"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL1PD5795",
      "DL1PD5203",
      "DL51GD2647",
      "DL1PD8309",
      "DL1PD5259",
      "DL1PD4982",
      "DL51GD2383",
      "DL51GD9202",
      "DL51GD2975",
      "DL1PD5028",
      "DL51EV3066",
      "DL1PD8288",
      "DL51EV0184",
      "DL1PD9069",
      "DL51GD8908"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL1PD6035",
      "DL51GD3500",
      "DL1PD8425",
      "DL51EV3762",
      "DL1PD6004",
      "DL1PD8982",
      "DL51GD2951",
      "DL51GD3231",
      "DL51EV9706",
      "DL1PD7754",
      "DL1PD6395",
      "DL51EV1865",
      "DL1PD8296",
      "DL51EV3529",
      "DL1PD8231"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL51EV1774",
      "DL51GD2890",
      "DL1PD4769",
      "DL1PD5113",
      "DL1PD5735",
      "DL1PD4973",
      "DL1PD5911",
      "DL51EV9768",
      "DL1PD7400",
      "DL51GD3365",
      "DL1PD8326",
      "DL1PD4337",
      "DL1PD5342",
      "DL1PD7484",
      "DL51EV0154"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL1PD5897",
      "DL51EV1447",
      "DL51EV2840",
      "DL1PD8334",
      "DL1PE0199",
      "DL51GD8749",
      "DL51GD3347",
      "DL1PD9554",
      "DL51GD2358",
      "DL1PD5999",
      "DL51EV2519",
      "DL1PD7552",
      "DL1PD5284",
      "DL51GD3737",
      "DL51GD1496"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL51GD2016",
      "DL51GD8701",
      "DL1PD8281",
      "DL1PD5947",
      "DL1PD8050",
      "DL1PD5421",
      "DL1PD5930",
      "DL1PD4467",
      "DL51GD2202",
      "DL1PD7564",
      "DL1PD8263",
      "DL1PD5922",
      "DL51GD2395",
      "DL51GD2238",
      "DL1PD5948"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL1PD4525",
      "DL51EV3300",
      "DL1PD5036",
      "DL1PD8310",
      "DL1PD4878",
      "DL1PD5575",
      "DL1PD8728",
      "DL1PD4987",
      "DL1PD8414",
      "DL1PD8327",
      "DL51EV3583",
      "DL51GD2937",
      "DL1PD5326",
      "DL1PD5242",
      "DL1PD5337"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL1PD5906",
      "DL1PD5936",
      "DL51GD2737",
      "DL1PD6148",
      "DL1PD5610",
      "DL1PD8490",
      "DL1PD5200",
      "DL1PD5601",
      "DL1PD8215",
      "DL1PD7881",
      "DL1PD5104",
      "DL51EV1825",
      "DL51GD8521",
      "DL1PD8190",
      "DL51EV9644"
    ]
  },
  {
    "operation_date": "2026-11-28",
    "vehicle_list": [
      "DL51GD8676",
      "DL51EV9734",
      "DL51GD8672",
      "DL51EV1827",
      "DL51GD3148",
      "DL51EV9718",
      "DL51EV1858",
      "DL51GD8538",
      "DL51EV1889",
      "DL51GD2638",
      "DL51EV9782",
      "DL1PD5422"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL1PD4960",
      "DL1PD4884",
      "DL1PD4778",
      "DL1PD5536",
      "DL51GD9663",
      "DL1PD9772",
      "DL51GD2303",
      "DL51GD2313",
      "DL51GD2906",
      "DL51GD2315",
      "DL1PD5992",
      "DL51GD4061",
      "DL51GD9659",
      "DL1PD5984",
      "DL51GD3221"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL51GD9576",
      "DL1PD5761",
      "DL1PD9973",
      "DL51EV0408",
      "DL51EV3116",
      "DL51EV3792",
      "DL51GD9029",
      "DL1PD5485",
      "DL1PD5699",
      "DL1PD5681",
      "DL1PD5704",
      "DL1PD4188",
      "DL1PD8750",
      "DL1PD4986",
      "DL1PD5124"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL51GD2604",
      "DL51GD2546",
      "DL1PD8344",
      "DL51GD9622",
      "DL1PD8285",
      "DL1PD8392",
      "DL51GD9060",
      "DL1PD6351",
      "DL1PD5231",
      "DL1PD8661",
      "DL51GD9084",
      "DL51GD2991",
      "DL1PD6016",
      "DL1PD8418",
      "DL51GD2358"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL51GD2258",
      "DL51EV3177",
      "DL51EV3709",
      "DL1PD4842",
      "DL51GD9099",
      "DL1PD5976",
      "DL1PD4851",
      "DL1PD5190",
      "DL1PD5892",
      "DL1PD5644",
      "DL51GD4210",
      "DL1PD4803",
      "DL1PD5381",
      "DL51EV9709",
      "DL51GD9089"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL1PD5874",
      "DL1PD7501",
      "DL1PD5468",
      "DL51GD9062",
      "DL51GD8935",
      "DL1PD5705",
      "DL51EV3175",
      "DL51GD9678",
      "DL1PD6450",
      "DL51EV3839",
      "DL1PD5112",
      "DL51GD9079",
      "DL1PD5515",
      "DL51GD9063",
      "DL1PD8756"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL1PD8378",
      "DL51GD3300",
      "DL1PD5091",
      "DL1PD4306",
      "DL1PD6943",
      "DL1PD8197",
      "DL51EV3519",
      "DL51GD9049",
      "DL51EV2043",
      "DL1PD5446",
      "DL1PD5621",
      "DL1PD8313",
      "DL1PD6378",
      "DL51GD9031",
      "DL1PD5907"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL51GD2263",
      "DL1PD5499",
      "DL1PD7354",
      "DL51GD3132",
      "DL51GD9565",
      "DL1PD6015",
      "DL1PD4984",
      "DL1PD8319",
      "DL1PD6062",
      "DL1PD8342",
      "DL1PD8376",
      "DL1PE0181",
      "DL1PD5514",
      "DL51GD9081",
      "DL1PD4565"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL1PD6019",
      "DL1PD8226",
      "DL51GD2554",
      "DL1PD8231",
      "DL51GD2257",
      "DL1PD4733",
      "DL1PD5698",
      "DL1PD8743",
      "DL1PD5452",
      "DL51EV1865",
      "DL51EV0816",
      "DL51EV3193",
      "DL1PD8333",
      "DL1PD9977",
      "DL1PD4612"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL51GD8576",
      "DL1PD8940",
      "DL51EV3796",
      "DL1PD5287",
      "DL1PD4750",
      "DL1PD4251",
      "DL1PD4246",
      "DL1PD4453",
      "DL1PD5192",
      "DL1PD5997",
      "DL1PD8470",
      "DL1PD7811",
      "DL51GD2363",
      "DL1PD6428",
      "DL51GD2068"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL51GD8530",
      "DL51GD9529",
      "DL1PD5781",
      "DL1PD5071",
      "DL1PD6053",
      "DL1PD8369",
      "DL1PD6691",
      "DL1PD9771",
      "DL1PD7538",
      "DL1PD5926",
      "DL51GD9033",
      "DL1PD5573",
      "DL1PE0129",
      "DL51EV3384",
      "DL1PD8335"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL1PD5614",
      "DL51GD9596",
      "DL1PD5943",
      "DL51GD9056",
      "DL1PD5640",
      "DL51GD9075",
      "DL1PD8362",
      "DL1PD6028",
      "DL1PD5088",
      "DL1PD4674",
      "DL51GD2984",
      "DL51EV3560",
      "DL51EV2662",
      "DL51GD2285",
      "DL51GD8969"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL1PE0276",
      "DL1PD6442",
      "DL1PD4965",
      "DL51EV0212",
      "DL1PE0171",
      "DL1PD8349",
      "DL51GD8710",
      "DL51GD9040",
      "DL1PD8821",
      "DL51GD2289",
      "DL51GD2694",
      "DL51GD9059",
      "DL51EV3788",
      "DL51GD8525",
      "DL1PD5183"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL51EV0851",
      "DL51EV3730",
      "DL1PD9493",
      "DL1PD6116",
      "DL1PD8288",
      "DL1PD5686",
      "DL1PD4603",
      "DL1PD4628",
      "DL1PD8466",
      "DL51EV2521",
      "DL1PD5493",
      "DL51GD8963",
      "DL1PD5281",
      "DL1PD9259",
      "DL1PD8318"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL1PD6877",
      "DL51GD2249",
      "DL1PD5314",
      "DL1PD6003",
      "DL51EV8718",
      "DL1PD8327",
      "DL51EV2585",
      "DL1PD5695",
      "DL1PD8230",
      "DL1PD6060",
      "DL1PD6009",
      "DL1PD8309",
      "DL1PD9894",
      "DL1PD6011",
      "DL51GD3757"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL51GD8911",
      "DL1PD4510",
      "DL1PD5948",
      "DL1PD6123",
      "DL51EV1622",
      "DL1PD4950",
      "DL1PD4853",
      "DL1PD4760",
      "DL1PD6043",
      "DL51GD9554",
      "DL1PD5204",
      "DL1PD4663",
      "DL1PD4602",
      "DL51EV3590",
      "DL1PD6046"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL51GD8686",
      "DL51GD9615",
      "DL51EV0447",
      "DL51EV3156",
      "DL51EV9931",
      "DL1PD4327",
      "DL1PD5670",
      "DL51EV0231",
      "DL1PD6470",
      "DL1PD6030",
      "DL1PD8445",
      "DL51EV3574",
      "DL51GD3369",
      "DL1PD5711",
      "DL1PD6157"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL1PD5757",
      "DL1PD8468",
      "DL51EV0298",
      "DL1PD5302",
      "DL1PD4194",
      "DL1PD7536",
      "DL1PD6110",
      "DL1PD8289",
      "DL1PD8348",
      "DL51GD2282",
      "DL1PD7361",
      "DL51GD2389",
      "DL1PD8817",
      "DL1PD4882",
      "DL1PE0448"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL51GD2910",
      "DL1PD8448",
      "DL1PD5273",
      "DL51GD4205",
      "DL1PD4648",
      "DL1PD5432",
      "DL1PD9829",
      "DL1PD5960",
      "DL1PD4855",
      "DL1PD5325",
      "DL1PD5132",
      "DL51EV0895",
      "DL51GD2248",
      "DL51GD2966",
      "DL1PD8281"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL51GD9003",
      "DL1PD8976",
      "DL1PD5151",
      "DL1PD4793",
      "DL51GD2238",
      "DL1PD8215",
      "DL1PD4256",
      "DL1PD8213",
      "DL1PD4816",
      "DL1PD6367",
      "DL1PE0213",
      "DL1PD5953",
      "DL1PD4716",
      "DL1PD7992",
      "DL1PD4697"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL1PD5496",
      "DL1PE0102",
      "DL1PD6034",
      "DL51GD9007",
      "DL1PD6050",
      "DL51EV3850",
      "DL1PD6199",
      "DL51GD3186",
      "DL51EV3143",
      "DL1PD6219",
      "DL1PD5475",
      "DL1PD8258",
      "DL1PD4814",
      "DL1PD5236",
      "DL1PE0198"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL1PD4561",
      "DL51GD9610",
      "DL1PD8137",
      "DL1PD4608",
      "DL51EV2581",
      "DL1PD5712",
      "DL51GD3349",
      "DL1PD4314",
      "DL1PD6129",
      "DL1PD6071",
      "DL1PD4221",
      "DL1PD6452",
      "DL1PD5696",
      "DL51EV4196",
      "DL1PD6135"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL1PD7542",
      "DL51EV0897",
      "DL1PD8358",
      "DL1PD8238",
      "DL1PD8723",
      "DL1PD8311",
      "DL1PD4506",
      "DL1PD8361",
      "DL1PD6737",
      "DL51EV0184",
      "DL51EV3728",
      "DL51GD2971",
      "DL1PD9722",
      "DL1PD8762",
      "DL1PD8326"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL1PD4968",
      "DL51GD2931",
      "DL51GD9799",
      "DL51GD8709",
      "DL1PD8816",
      "DL1PD4706",
      "DL1PD4355",
      "DL51EV2030",
      "DL51EV0884",
      "DL1PD8320",
      "DL1PD5154",
      "DL51GD3365",
      "DL51GD9014",
      "DL1PD7988",
      "DL51EV3555"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL1PD6017",
      "DL1PD5909",
      "DL1PD8202",
      "DL1PD6069",
      "DL1PD5140",
      "DL1PD8456",
      "DL1PD4989",
      "DL1PD8450",
      "DL51EV3016",
      "DL1PD4839",
      "DL1PD8742",
      "DL1PD5938",
      "DL51GD9284",
      "DL51EV3794",
      "DL51GD9092"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL1PD5247",
      "DL1PD8389",
      "DL1PD8245",
      "DL51GD8919",
      "DL51GD2521",
      "DL1PD4919",
      "DL51GD8726",
      "DL1PD5338",
      "DL1PD4367",
      "DL1PD6136",
      "DL1PD4280",
      "DL1PD4315",
      "DL1PD8286",
      "DL51GD3747",
      "DL1PD8351"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL1PD6422",
      "DL1PD6107",
      "DL1PD4969",
      "DL51GD9096",
      "DL1PD8359",
      "DL1PD5330",
      "DL1PD9734",
      "DL1PD4284",
      "DL1PD6134",
      "DL1PD4375",
      "DL1PD9965",
      "DL1PD4346",
      "DL1PD5373",
      "DL1PD8471",
      "DL51GD2240"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL1PD9554",
      "DL1PD7981",
      "DL51EV3034",
      "DL1PD5461",
      "DL51GD9013",
      "DL1PD6101",
      "DL1PD5336",
      "DL51GD8993",
      "DL51EV0203",
      "DL51EV2633",
      "DL51GD9057",
      "DL1PD7557",
      "DL1PD5395",
      "DL51GD9094",
      "DL1PD9656"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL51GD9077",
      "DL51EV0520",
      "DL51GD8417",
      "DL51GD9044",
      "DL1PD8243",
      "DL51GD9074",
      "DL1PD5942",
      "DL1PD7945",
      "DL51GD2259",
      "DL1PD6377",
      "DL1PD8287",
      "DL51EV3122",
      "DL1PD7973",
      "DL1PD5462",
      "DL1PD5962"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL1PD5083",
      "DL1PD5470",
      "DL1PD6137",
      "DL1PD4594",
      "DL1PD8218",
      "DL1PD6154",
      "DL1PD4676",
      "DL1PD5836",
      "DL1PD5042",
      "DL51GD3744",
      "DL1PD8270",
      "DL1PD4847",
      "DL1PD8204",
      "DL1PD4273",
      "DL51EV0674"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL51GD8784",
      "DL51EV1727",
      "DL1PD4948",
      "DL51GD9161",
      "DL1PD9891",
      "DL1PD6801",
      "DL51EV3108",
      "DL1PD5797",
      "DL1PD5428",
      "DL51EV8669",
      "DL1PD5137",
      "DL1PD4591",
      "DL1PD6021",
      "DL51GD9042",
      "DL1PD4661"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL1PD8316",
      "DL51GD3134",
      "DL1PD5629",
      "DL1PD5135",
      "DL51GD2239",
      "DL1PD6127",
      "DL1PD6037",
      "DL51GD8942",
      "DL1PD5474",
      "DL51EV4022",
      "DL1PD5908",
      "DL51EV3062",
      "DL51GD8909",
      "DL1PD9552",
      "DL1PD4749"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL51GD2583",
      "DL51GD9017",
      "DL1PD8357",
      "DL51GD9519",
      "DL51GD8974",
      "DL51GD9025",
      "DL1PD9535",
      "DL1PD4235",
      "DL1PD5349",
      "DL1PD7950",
      "DL51GD8556",
      "DL1PD6051",
      "DL1PD5120",
      "DL1PD8413",
      "DL1PD5450"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL51EV4177",
      "DL1PD6006",
      "DL1PD4872",
      "DL51GD9726",
      "DL1PD5872",
      "DL1PD5147",
      "DL51EV3245",
      "DL1PD7562",
      "DL1PD6035",
      "DL51GD8903",
      "DL51EV0491",
      "DL51EV3154",
      "DL1PD7498",
      "DL1PD8696",
      "DL1PD5445"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL51GD2323",
      "DL51EV9756",
      "DL51GD8948",
      "DL1PD4275",
      "DL1PD4321",
      "DL1PD4638",
      "DL51EV2066",
      "DL1PD4891",
      "DL51GD9672",
      "DL51GD2857",
      "DL1PD4811",
      "DL51GD8799",
      "DL51EV1697",
      "DL51EV0154",
      "DL1PD7923"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL51GD9068",
      "DL1PD6067",
      "DL1PD5340",
      "DL1PD8011",
      "DL1PD8180",
      "DL51EV9519",
      "DL1PD4344",
      "DL51GD2217",
      "DL1PD5913",
      "DL51EV3723",
      "DL1PD6269",
      "DL51GD9055",
      "DL51GD2385",
      "DL1PD4197",
      "DL1PD4489"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL1PD4129",
      "DL1PD5418",
      "DL51EV0821",
      "DL1PD6108",
      "DL1PD5375",
      "DL1PD7484",
      "DL1PD5178",
      "DL51GD8924",
      "DL1PD5944",
      "DL1PD8253",
      "DL1PD4672",
      "DL51EV0438",
      "DL51GD9696",
      "DL1PD7533",
      "DL51EV1780"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL51GD2908",
      "DL1PD4633",
      "DL1PD4325",
      "DL1PD5910",
      "DL1PD7528",
      "DL51EV3746",
      "DL1PD9169",
      "DL1PD5488",
      "DL1PD9562",
      "DL1PD5933",
      "DL1PD6126",
      "DL1PD4630",
      "DL51EV3155",
      "DL51EV3209",
      "DL1PD8078"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL1PD7906",
      "DL51GD8409",
      "DL1PD9930",
      "DL1PD6089",
      "DL51EV1737",
      "DL1PD4742",
      "DL1PD5895",
      "DL51EV3516",
      "DL1PD8337",
      "DL1PD4874",
      "DL51GD9206",
      "DL1PD5853",
      "DL1PD6008",
      "DL1PD5406",
      "DL51GD2527"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL1PD4621",
      "DL1PD5282",
      "DL51EV9738",
      "DL51GD2254",
      "DL1PD5005",
      "DL51GD2218",
      "DL1PD6358",
      "DL51GD2214",
      "DL1PD6145",
      "DL51GD3303",
      "DL51EV1762",
      "DL51GD2638",
      "DL1PD5229",
      "DL1PD6368",
      "DL1PD5101"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL1PD6020",
      "DL1PD5144",
      "DL1PD5912",
      "DL1PD5778",
      "DL1PD6270",
      "DL1PD6042",
      "DL1PD5896",
      "DL1PD9976",
      "DL1PD5272",
      "DL1PD6005",
      "DL51GD2631",
      "DL1PD5952",
      "DL1PD8443",
      "DL1PD5881",
      "DL1PD5937"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL1PD6148",
      "DL1PD5995",
      "DL1PD5880",
      "DL1PD4769",
      "DL1PD6128",
      "DL51EV2595",
      "DL1PD8263",
      "DL1PD6234",
      "DL1PD5157",
      "DL1PD8479",
      "DL1PD5067",
      "DL1PD5076",
      "DL1PD4926",
      "DL1PD8228",
      "DL1PD5893"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL1PD5276",
      "DL1PD5583",
      "DL1PD9005",
      "DL1PD6117",
      "DL51GD2790",
      "DL51GD2537",
      "DL1PD5169",
      "DL1PD9927",
      "DL51GD2337",
      "DL1PD8220",
      "DL51EV3191",
      "DL1PD5581",
      "DL51GD2610",
      "DL1PD9982",
      "DL1PD6151"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL51GD3122",
      "DL1PD5760",
      "DL51EV1750",
      "DL1PD5244",
      "DL51GD3114",
      "DL1PD5914",
      "DL1PD8328",
      "DL1PD6086",
      "DL1PD8505",
      "DL51GD2576",
      "DL51EV2076",
      "DL1PD4258",
      "DL51EV3910",
      "DL1PD4604",
      "DL1PD4856"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL1PD6044",
      "DL51EV2653",
      "DL51GD8721",
      "DL51GD9012",
      "DL51EV3922",
      "DL51GD2205",
      "DL51GD2518",
      "DL1PD6025",
      "DL1PD7502",
      "DL1PD4302",
      "DL1PD6164",
      "DL51EV9747",
      "DL1PD8184",
      "DL1PD5437",
      "DL1PD4598"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL1PD7978",
      "DL51GD8692",
      "DL1PD8745",
      "DL51EV2034",
      "DL51GD2365",
      "DL51EV3180",
      "DL1PD5363",
      "DL1PD8768",
      "DL1PE0510",
      "DL51GD2345",
      "DL1PD5391",
      "DL1PE0635",
      "DL51GD8523",
      "DL1PD5651",
      "DL51GD3781"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL51GD2642",
      "DL1PD6768",
      "DL1PD8323",
      "DL1PE0145",
      "DL1PD4705",
      "DL1PD5919",
      "DL1PD4245",
      "DL1PD4623",
      "DL1PD8463",
      "DL51GD9021",
      "DL1PD9923",
      "DL1PD9951",
      "DL1PD5241",
      "DL51EV3551",
      "DL51GD8664"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL1PD7700",
      "DL51EV3334",
      "DL1PD8385",
      "DL1PD4211",
      "DL51EV1749",
      "DL1PD9659",
      "DL51EV2574",
      "DL1PD5634",
      "DL51GD2376",
      "DL1PD4665",
      "DL1PD8208",
      "DL51GD9757",
      "DL1PD8302",
      "DL1PD9635",
      "DL1PD8280"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL51GD8615",
      "DL51GD2757",
      "DL51EV3104",
      "DL1PD5653",
      "DL1PD8241",
      "DL1PD5313",
      "DL1PD8343",
      "DL51EV4051",
      "DL1PD7517",
      "DL51GD2825",
      "DL51GD8994",
      "DL51EV0451",
      "DL1PD9870",
      "DL1PD8225",
      "DL51GD2293"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL1PD5064",
      "DL51GD8521",
      "DL1PD8639",
      "DL51GD2327",
      "DL1PD5218",
      "DL51EV3176",
      "DL1PD8490",
      "DL1PD8222",
      "DL51EV3199",
      "DL1PD8404",
      "DL1PD5610",
      "DL51GD8590",
      "DL1PD5069",
      "DL1PD4952",
      "DL1PD9638"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL1PD8334",
      "DL51GD9009",
      "DL1PD8037",
      "DL1PE0613",
      "DL1PD6855",
      "DL1PD5985",
      "DL1PD5036",
      "DL51EV3521",
      "DL1PD8060",
      "DL1PD4634",
      "DL51GD2689",
      "DL1PD9058",
      "DL1PD5047",
      "DL1PD8973",
      "DL1PD4780"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL1PD9756",
      "DL1PD6178",
      "DL1PD4678",
      "DL51EV8681",
      "DL1PD5957",
      "DL1PD8729",
      "DL51GD8781",
      "DL1PD7925",
      "DL1PD4970",
      "DL1PD7890",
      "DL1PD7926",
      "DL1PD4317",
      "DL1PD5886",
      "DL1PD8209",
      "DL51GD2235"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL51EV3167",
      "DL51EV3170",
      "DL1PD8363",
      "DL51EV1718",
      "DL1PD4837",
      "DL51GD3105",
      "DL51GD2942",
      "DL51EV3168",
      "DL51EV0143",
      "DL51EV0830",
      "DL1PD7915",
      "DL1PD9674",
      "DL51GD4229",
      "DL1PD4206",
      "DL51GD2228"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL1PD8638",
      "DL1PD4982",
      "DL1PD4913",
      "DL1PD8190",
      "DL51GD2578",
      "DL1PD8528",
      "DL1PD7303",
      "DL1PD8234",
      "DL1PD7595",
      "DL1PD5315",
      "DL51GD9097",
      "DL51GD8532",
      "DL1PE0434",
      "DL51EV3741",
      "DL1PD4600"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL1PD7954",
      "DL51GD2299",
      "DL1PD7888",
      "DL1PD8815",
      "DL51GD2691",
      "DL1PD7482",
      "DL1PD5106",
      "DL1PD8304",
      "DL1PD5376",
      "DL1PD5810",
      "DL1PD8279",
      "DL1PD5808",
      "DL51GD8972",
      "DL1PD7399",
      "DL51GD8698"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL1PD8534",
      "DL1PD9527",
      "DL1PD5991",
      "DL1PD5343",
      "DL1PD7487",
      "DL51GD2342",
      "DL1PD8350",
      "DL1PD8227",
      "DL51GD2979",
      "DL51GD2890",
      "DL1PD5682",
      "DL51GD3743",
      "DL51EV0829",
      "DL51GD2860",
      "DL51EV3157"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL51GD2534",
      "DL51EV3210",
      "DL51GD3500",
      "DL1PD4131",
      "DL51GD8981",
      "DL1PD6038",
      "DL51EV3250",
      "DL51GD3231",
      "DL1PD5735",
      "DL1PD5251",
      "DL1PD5203",
      "DL51EV9765",
      "DL1PD8324",
      "DL51EV2018",
      "DL1PD4642"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL51GD9002",
      "DL51GD8599",
      "DL51EV3572",
      "DL1PD7326",
      "DL1PD9506",
      "DL1PD4331",
      "DL1PD9809",
      "DL1PD8937",
      "DL1PD8194",
      "DL1PD4973",
      "DL51EV2845",
      "DL1PD5025",
      "DL1PD7491",
      "DL51GD9047",
      "DL1PD9815"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL1PD6072",
      "DL1PD7546",
      "DL51EV1753",
      "DL51GD2520",
      "DL51EV1412",
      "DL1PD8233",
      "DL1PD5867",
      "DL1PD9539",
      "DL1PD7617",
      "DL1PD6041",
      "DL1PD8810",
      "DL51GD3182",
      "DL1PD5075",
      "DL1PD5274",
      "DL1PD5885"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL51GD8739",
      "DL1PD6168",
      "DL1PD5342",
      "DL51GD2223",
      "DL51EV1758",
      "DL1PD8790",
      "DL51GD8549",
      "DL51GD2507",
      "DL1PD5720",
      "DL51GD2951",
      "DL51GD2210",
      "DL51GD8995",
      "DL51EV3762",
      "DL1PD8185",
      "DL1PD8276"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL51GD3283",
      "DL1PD5059",
      "DL1PD5212",
      "DL51EV3118",
      "DL1PD5977",
      "DL1PD7547",
      "DL1PD5923",
      "DL1PD4359",
      "DL1PD4525",
      "DL51EV3098",
      "DL1PD5904",
      "DL1PD5889",
      "DL1PD8438",
      "DL1PD6163",
      "DL51GD2547"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL1PD5284",
      "DL1PD8957",
      "DL1PD4987",
      "DL1PD7914",
      "DL1PD8796",
      "DL1PD7942",
      "DL1PD5220",
      "DL1PD5372",
      "DL1PD5186",
      "DL51EV3781",
      "DL1PD5668",
      "DL1PD6778",
      "DL1PD8485",
      "DL1PD8259",
      "DL1PD4878"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL51GD3345",
      "DL51EV3690",
      "DL1PD5601",
      "DL51EV1832",
      "DL51GD8584",
      "DL51GD8681",
      "DL1PD5972",
      "DL51EV1820",
      "DL51EV1806",
      "DL51EV9786",
      "DL51GD8537",
      "DL1PD5751",
      "DL51EV1855",
      "DL51GD2641",
      "DL51GD8498"
    ]
  },
  {
    "operation_date": "2026-11-29",
    "vehicle_list": [
      "DL51EV9784",
      "DL51EV1862",
      "DL51GD8979",
      "DL51GD3206",
      "DL51EV9718",
      "DL1PD5126",
      "DL1PD9626",
      "DL1PD9571",
      "DL1PD8340"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL1PD4960",
      "DL1PD4844",
      "DL1PD4884",
      "DL1PD4856",
      "DL51GD9084",
      "DL1PD5992",
      "DL51EV3101",
      "DL51GD9659",
      "DL1PD5984",
      "DL51GD3221",
      "DL51GD4061",
      "DL1PD8768",
      "DL1PD5761",
      "DL51GD9757",
      "DL1PD6060"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL1PD4778",
      "DL51EV3555",
      "DL51GD2235",
      "DL1PD5418",
      "DL51GD2315",
      "DL51GD9576",
      "DL51GD2240",
      "DL1PE0188",
      "DL1PD6016",
      "DL1PD8973",
      "DL1PD5681",
      "DL1PD9964",
      "DL1PD4769",
      "DL1PD8357",
      "DL1PD4188"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL1PD4986",
      "DL51EV3092",
      "DL51GD2906",
      "DL1PD8250",
      "DL1PD5124",
      "DL1PD7622",
      "DL51GD9622",
      "DL1PD5704",
      "DL51EV0408",
      "DL1PD8344",
      "DL51GD9663",
      "DL51GD9029",
      "DL1PD6428",
      "DL51GD9678",
      "DL1PD6470"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL1PD5190",
      "DL1PD4842",
      "DL1PD5076",
      "DL51EV2518",
      "DL1PD5705",
      "DL51GD9554",
      "DL51GD2638",
      "DL51EV1897",
      "DL51EV9888",
      "DL1PD6717",
      "DL51GD2546",
      "DL51GD2285",
      "DL1PD4306",
      "DL51GD9529",
      "DL1PD4851"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL1PD9959",
      "DL51GD2642",
      "DL1PD5886",
      "DL1PD5468",
      "DL51EV3781",
      "DL1PD8563",
      "DL51GD9615",
      "DL51GD8935",
      "DL1PD8940",
      "DL1PD5833",
      "DL1PD5431",
      "DL1PD6019",
      "DL51EV1882",
      "DL1PD6351",
      "DL51GD4210"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL51GD9081",
      "DL51GD9092",
      "DL1PD5126",
      "DL51GD3132",
      "DL1PD5621",
      "DL1PD8432",
      "DL1PD4733",
      "DL1PD5644",
      "DL1PD6943",
      "DL1PD5995",
      "DL1PD6015",
      "DL1PD8326",
      "DL1PD8737",
      "DL51GD9565",
      "DL1PD5446"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL1PD5892",
      "DL51GD9610",
      "DL51GD9596",
      "DL51GD2518",
      "DL1PD5907",
      "DL51EV0298",
      "DL51EV3553",
      "DL1PD8335",
      "DL1PD6062",
      "DL1PD5514",
      "DL51EV3549",
      "DL1PD5985",
      "DL1PD4803",
      "DL1PD4857",
      "DL1PD4746"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL1PD4588",
      "DL1PD5997",
      "DL1PD6046",
      "DL51EV3131",
      "DL1PD8319",
      "DL51GD9012",
      "DL51GD2931",
      "DL1PD5452",
      "DL1PD8333",
      "DL1PD5838",
      "DL51EV0438",
      "DL1PD4684",
      "DL51GD8576",
      "DL1PD8367",
      "DL1PD4612"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL1PD5725",
      "DL1PD6110",
      "DL1PD5698",
      "DL1PD6025",
      "DL51GD2239",
      "DL1PD8212",
      "DL1PD4984",
      "DL1PD8226",
      "DL1PD8455",
      "DL1PD5112",
      "DL1PD5499",
      "DL1PD7811",
      "DL1PD5071",
      "DL1PD7354",
      "DL1PD5938"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL1PD8251",
      "DL1PD4832",
      "DL51GD9033",
      "DL1PD5157",
      "DL1PD4565",
      "DL1PD4251",
      "DL1PD6116",
      "DL51EV3154",
      "DL51GD2550",
      "DL1PD8202",
      "DL51GD9097",
      "DL1PD4453",
      "DL1PD9891",
      "DL51GD9060",
      "DL1PD5088"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL51GD8993",
      "DL1PD4950",
      "DL1PD8369",
      "DL51EV3266",
      "DL1PD8361",
      "DL51EV3708",
      "DL51GD9099",
      "DL51GD2694",
      "DL51GD2984",
      "DL51EV3384",
      "DL51EV0651",
      "DL1PD6113",
      "DL1PE0159",
      "DL51EV3551",
      "DL51EV9775"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL1PD6453",
      "DL51GD9161",
      "DL1PD6378",
      "DL1PE0171",
      "DL1PD8439",
      "DL1PD4603",
      "DL51GD2554",
      "DL1PD6117",
      "DL1PE0132",
      "DL1PD6028",
      "DL51GD8556",
      "DL51GD8409",
      "DL1PD4663",
      "DL1PD5614",
      "DL1PD6125"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL51EV8675",
      "DL1PD8821",
      "DL1PD5640",
      "DL1PD7528",
      "DL1PD5137",
      "DL1PD5943",
      "DL1PD5314",
      "DL51GD8933",
      "DL1PD5183",
      "DL51GD8525",
      "DL1PD5699",
      "DL51EV0895",
      "DL1PD6442",
      "DL1PD5695",
      "DL1PD8204"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL1PD5780",
      "DL1PD8334",
      "DL51EV8690",
      "DL51GD2289",
      "DL1PD4968",
      "DL1PD4510",
      "DL51GD2243",
      "DL1PD5302",
      "DL1PD8343",
      "DL1PD5236",
      "DL1PD6828",
      "DL1PD5098",
      "DL1PD6877",
      "DL1PD5975",
      "DL51EV0447"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL1PD5406",
      "DL1PD4369",
      "DL51EV0830",
      "DL1PD5389",
      "DL1PD5797",
      "DL1PD4712",
      "DL1PD5670",
      "DL51EV0829",
      "DL1PD8302",
      "DL1PD6043",
      "DL1PD8267",
      "DL1PD5281",
      "DL51EV0816",
      "DL1PD5573",
      "DL1PD4760"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL1PD8062",
      "DL1PD4674",
      "DL51EV1722",
      "DL1PD8892",
      "DL1PD6068",
      "DL51EV3171",
      "DL1PD5880",
      "DL51GD3348",
      "DL51EV0184",
      "DL51EV3156",
      "DL1PD8290",
      "DL51GD2910",
      "DL51GD2789",
      "DL51EV0231",
      "DL51EV3850"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL51GD8686",
      "DL51EV3541",
      "DL1PD8445",
      "DL1PD6053",
      "DL1PD5757",
      "DL1PD4352",
      "DL1PD4194",
      "DL1PD9966",
      "DL51GD8963",
      "DL51GD3397",
      "DL1PD5711",
      "DL1PD8456",
      "DL51GD3729",
      "DL1PD4608",
      "DL51GD9284"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL1PD4697",
      "DL1PD8505",
      "DL1PD8207",
      "DL1PD6738",
      "DL1PD8163",
      "DL1PD5204",
      "DL1PD8211",
      "DL1PD5445",
      "DL1PD5325",
      "DL51EV9986",
      "DL1PD5132",
      "DL51EV9770",
      "DL1PD5151",
      "DL1PD6030",
      "DL1PD9742"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL1PD8894",
      "DL51GD9055",
      "DL51GD2547",
      "DL51GD8681",
      "DL1PD7563",
      "DL51EV3122",
      "DL1PD7867",
      "DL1PD8313",
      "DL1PD9493",
      "DL1PD7545",
      "DL1PD7484",
      "DL51GD3976",
      "DL1PD4256",
      "DL51EV3590",
      "DL1PD9699"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL51GD9519",
      "DL1PD6199",
      "DL51GD9042",
      "DL1PD5386",
      "DL1PD6219",
      "DL1PD4882",
      "DL1PD4716",
      "DL1PD5896",
      "DL51GD2966",
      "DL1PD5932",
      "DL51GD9014",
      "DL1PD5712",
      "DL1PD4816",
      "DL1PD6034",
      "DL51GD9025"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL1PD5432",
      "DL1PD8263",
      "DL51EV2018",
      "DL1PD6452",
      "DL51GD3226",
      "DL1PD8258",
      "DL1PD6051",
      "DL1PE0618",
      "DL1PD8311",
      "DL1PD6157",
      "DL1PD6450",
      "DL1PD4855",
      "DL1PD5415",
      "DL1PD5696",
      "DL1PD4706"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL51EV3745",
      "DL1PD4368",
      "DL1PD6358",
      "DL51GD2971",
      "DL51GD3349",
      "DL1PD8522",
      "DL51GD8551",
      "DL1PD8257",
      "DL51EV3533",
      "DL1PD8215",
      "DL1PD5349",
      "DL51EV3016",
      "DL1PD6042",
      "DL1PD6005",
      "DL1PD5381"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL1PD7650",
      "DL1PD8905",
      "DL1PD6069",
      "DL1PD4284",
      "DL1PD4747",
      "DL1PD6683",
      "DL1PD8680",
      "DL1PD4221",
      "DL1PD6017",
      "DL1PD4788",
      "DL1PD5140",
      "DL1PD8696",
      "DL1PD5836",
      "DL1PD9582",
      "DL1PD4672"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL1PD8255",
      "DL1PD5496",
      "DL51GD2261",
      "DL51EV3132",
      "DL1PD6071",
      "DL51EV0884",
      "DL51GD2737",
      "DL1PD4280",
      "DL1PD5936",
      "DL1PD5129",
      "DL1PD8287",
      "DL1PD7884",
      "DL1PD4554",
      "DL1PE0294",
      "DL51GD8417"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL1PD5154",
      "DL1PD4561",
      "DL51GD9007",
      "DL1PD6003",
      "DL1PD8327",
      "DL51EV2034",
      "DL51GD9003",
      "DL1PD8355",
      "DL51GD8903",
      "DL1PD4346",
      "DL1PD4839",
      "DL1PD8228",
      "DL1PD4648",
      "DL51GD9089",
      "DL1PD5338"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL1PD5942",
      "DL1PD7920",
      "DL51GD9013",
      "DL1PD6050",
      "DL1PD8300",
      "DL51EV0821",
      "DL51GD8924",
      "DL1PD4989",
      "DL51EV1631",
      "DL51GD9672",
      "DL1PD6708",
      "DL1PD8342",
      "DL51GD2246",
      "DL1PD4847",
      "DL1PD5282"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL1PD4186",
      "DL1PD5634",
      "DL1PD8182",
      "DL51GD2521",
      "DL1PD5161",
      "DL1PD7552",
      "DL1PD4227",
      "DL51GD9044",
      "DL1PD6135",
      "DL51EV0203",
      "DL1PD8815",
      "DL1PD5247",
      "DL1PD9559",
      "DL51EV3690",
      "DL1PD9922"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL1PD9669",
      "DL51GD9032",
      "DL1PD7929",
      "DL1PD5217",
      "DL1PD7544",
      "DL1PD7557",
      "DL51EV3722",
      "DL51GD9096",
      "DL1PD5461",
      "DL1PD4591",
      "DL1PD6134",
      "DL1PD4952",
      "DL1PD8650",
      "DL1PD6377",
      "DL1PD8296"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL1PD5581",
      "DL1PD9815",
      "DL51GD2389",
      "DL1PD6129",
      "DL1PD5012",
      "DL51EV2892",
      "DL1PD9528",
      "DL51GD2197",
      "DL1PD6108",
      "DL1PD5462",
      "DL1PD5771",
      "DL1PD5470",
      "DL1PD8208",
      "DL51GD2383",
      "DL51EV0520"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL1PD5083",
      "DL51EV3343",
      "DL51GD9047",
      "DL1PD4594",
      "DL51EV9782",
      "DL1PD7983",
      "DL51GD9059",
      "DL1PD6104",
      "DL51EV3596",
      "DL51GD3231",
      "DL51EV3950",
      "DL1PD5649",
      "DL51GD8919",
      "DL1PD6154",
      "DL1PD6037"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL1PD5909",
      "DL1PD7501",
      "DL1PD4559",
      "DL51EV3062",
      "DL51GD2395",
      "DL51GD9062",
      "DL1PD6021",
      "DL1PD6127",
      "DL1PD6067",
      "DL1PD8048",
      "DL1PD7535",
      "DL1PD5638",
      "DL1PD5428",
      "DL1PD4926",
      "DL1PD6792"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL1PD6107",
      "DL1PD5474",
      "DL1PD9484",
      "DL51GD2148",
      "DL51GD9017",
      "DL1PD4661",
      "DL51GD9094",
      "DL51GD9031",
      "DL1PD4463",
      "DL1PD4602",
      "DL1PD4630",
      "DL1PD8938",
      "DL1PD9734",
      "DL1PD7647",
      "DL1PD4638"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL51EV0212",
      "DL1PD8425",
      "DL1PD5897",
      "DL1PD4615",
      "DL51GD4249",
      "DL1PD4355",
      "DL51GD9077",
      "DL1PD5336",
      "DL51GD8784",
      "DL1PD5056",
      "DL1PD5330",
      "DL51GD8972",
      "DL51EV3519",
      "DL51EV1849",
      "DL51GD2278"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL51GD8543",
      "DL51GD8994",
      "DL1PD8413",
      "DL51GD8942",
      "DL51GD3747",
      "DL1PD4891",
      "DL51GD9068",
      "DL51EV9092",
      "DL51GD8917",
      "DL1PD5376",
      "DL51EV3107",
      "DL1PD4197",
      "DL1PD5536",
      "DL51EV2076",
      "DL51GD9726"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL1PD7546",
      "DL1PD5974",
      "DL1PD4190",
      "DL1PD8534",
      "DL1PD7486",
      "DL1PD6006",
      "DL1PD8279",
      "DL1PD7914",
      "DL1PD6269",
      "DL51EV9796",
      "DL1PD7891",
      "DL1PD5894",
      "DL1PD6137",
      "DL51GD9009",
      "DL51EV3245"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL1PD5819",
      "DL1PD4321",
      "DL1PD5937",
      "DL51EV0154",
      "DL51GD9088",
      "DL51GD2385",
      "DL51GD9057",
      "DL1PD4129",
      "DL1PD4811",
      "DL51GD9206",
      "DL1PD8233",
      "DL51EV3800",
      "DL1PD5272",
      "DL1PD5639",
      "DL1PD5821"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL51GD2238",
      "DL51EV9716",
      "DL1PD5278",
      "DL1PD5944",
      "DL1PD5810",
      "DL1PD5918",
      "DL51GD2908",
      "DL1PD5910",
      "DL51GD2245",
      "DL1PD5395",
      "DL1PD4245",
      "DL1PD5895",
      "DL51EV1791",
      "DL51EV3537",
      "DL51GD9021"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL51GD9075",
      "DL1PD5178",
      "DL1PD5939",
      "DL1PD9854",
      "DL1PD8245",
      "DL51EV3209",
      "DL1PD4489",
      "DL51EV9519",
      "DL1PD4633",
      "DL1PD7482",
      "DL1PD4742",
      "DL1PD8328",
      "DL51GD8584",
      "DL51EV9768",
      "DL1PD5488"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL1PD7928",
      "DL1PD4344",
      "DL1PD8285",
      "DL1PD8055",
      "DL1PD8924",
      "DL1PD5229",
      "DL51GD9696",
      "DL1PD8316",
      "DL1PD8982",
      "DL1PD6270",
      "DL1PD4341",
      "DL1PD6089",
      "DL51GD8760",
      "DL1PD6041",
      "DL1PD7870"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL51EV3782",
      "DL1PD8318",
      "DL1PD6128",
      "DL51GD2851",
      "DL1PD8047",
      "DL51GD8741",
      "DL1PD4353",
      "DL51GD2287",
      "DL51EV3087",
      "DL1PD5036",
      "DL51EV3148",
      "DL51EV2560",
      "DL51GD3345",
      "DL1PD5960",
      "DL51GD3111"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL1PD4913",
      "DL1PD6123",
      "DL1PD5912",
      "DL1PD5993",
      "DL1PD5340",
      "DL51EV9754",
      "DL1PD5025",
      "DL51GD9049",
      "DL1PD5904",
      "DL1PD5933",
      "DL1PD6393",
      "DL1PD6004",
      "DL1PD5949",
      "DL1PD8271",
      "DL1PD5952"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL51GD2221",
      "DL1PD7236",
      "DL1PD5743",
      "DL51EV2515",
      "DL1PD5774",
      "DL1PD6101",
      "DL1PD5287",
      "DL1PD4340",
      "DL1PD4814",
      "DL1PD4944",
      "DL51GD2611",
      "DL1PD6010",
      "DL1PD5485",
      "DL51GD2321",
      "DL1PD4170"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL1PD5865",
      "DL1PD5607",
      "DL1PD5577",
      "DL1PD5817",
      "DL1PD4315",
      "DL1PD5014",
      "DL1PD5958",
      "DL1PD4948",
      "DL1PD5211",
      "DL1PD5322",
      "DL1PD4600",
      "DL1PD6002",
      "DL51GD2631",
      "DL1PD6061",
      "DL1PD5348"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL1PD4330",
      "DL1PD5738",
      "DL1PD5972",
      "DL1PD5991",
      "DL1PD9939",
      "DL1PD5905",
      "DL1PD8451",
      "DL1PD5977",
      "DL1PD5928",
      "DL1PD5959",
      "DL1PD5970",
      "DL1PD5437",
      "DL1PD5722",
      "DL51GD3122",
      "DL51GD2857"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL1PD5920",
      "DL1PD7976",
      "DL1PD5947",
      "DL1PD6180",
      "DL1PD4639",
      "DL51GD3114",
      "DL1PD9956",
      "DL1PD8272",
      "DL51GD3916",
      "DL51EV3776",
      "DL1PD4641",
      "DL1PD6234",
      "DL1PD5727",
      "DL1PD6722",
      "DL1PD9847"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL51GD3369",
      "DL1PD4604",
      "DL51EV0674",
      "DL51GD2228",
      "DL51EV1779",
      "DL1PD8190",
      "DL1PD7502",
      "DL1PD5181",
      "DL51EV9721",
      "DL1PD8185",
      "DL1PD8660",
      "DL51EV3796",
      "DL1PD8550",
      "DL1PD5597",
      "DL1PD8956"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL1PD5667",
      "DL1PD7491",
      "DL51EV3138",
      "DL1PD4598",
      "DL51EV3200",
      "DL51EV3747",
      "DL1PD4665",
      "DL51GD4046",
      "DL1PD7942",
      "DL1PD8336",
      "DL1PD4673",
      "DL1PD5950",
      "DL1PD5391",
      "DL51GD2862",
      "DL1PD5197"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL51GD8781",
      "DL1PD8391",
      "DL51EV3144",
      "DL1PD8323",
      "DL51GD2123",
      "DL51GD8692",
      "DL51GD8523",
      "DL51GD2610",
      "DL51EV3715",
      "DL51EV3723",
      "DL1PD8350",
      "DL1PD5074",
      "DL51GD8908",
      "DL1PD8307",
      "DL51GD2589"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL1PD5668",
      "DL1PD8943",
      "DL1PD4184",
      "DL51GD9799",
      "DL1PD8766",
      "DL1PD9760",
      "DL1PE0103",
      "DL51GD9234",
      "DL1PD5069",
      "DL1PD5218",
      "DL1PD8236",
      "DL1PD6166",
      "DL1PD8359",
      "DL1PD8884",
      "DL1PE0691"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL51EV2043",
      "DL1PD5146",
      "DL1PD6681",
      "DL51EV0851",
      "DL51EV0123",
      "DL1PD6064",
      "DL1PD8210",
      "DL1PD8269",
      "DL1PD4799",
      "DL51GD8945",
      "DL1PD8467",
      "DL1PD4302",
      "DL1PD4310",
      "DL1PD5111",
      "DL1PD5167"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL51GD2533",
      "DL51GD2282",
      "DL51GD9074",
      "DL51EV3737",
      "DL51EV3834",
      "DL1PD4610",
      "DL51EV9719",
      "DL1PD8468",
      "DL1PD6173",
      "DL1PD7499",
      "DL51GD2876",
      "DL51GD3115",
      "DL1PD7994",
      "DL51GD2825",
      "DL1PD4323"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL1PD8388",
      "DL1PD4707",
      "DL1PD8380",
      "DL51GD8956",
      "DL1PD5120",
      "DL51GD2920",
      "DL1PD8220",
      "DL51EV3170",
      "DL1PD8306",
      "DL1PE0139",
      "DL1PD9930",
      "DL1PD9655",
      "DL1PD5212",
      "DL51EV3569",
      "DL51GD8566"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL1PD9906",
      "DL1PD8189",
      "DL1PD9919",
      "DL51EV0448",
      "DL51EV0491",
      "DL1PD8304",
      "DL51GD2345",
      "DL1PD8368",
      "DL51EV3702",
      "DL1PD4085",
      "DL1PD7966",
      "DL51GD8615",
      "DL1PD5823",
      "DL51EV3118",
      "DL1PD7074"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL1PD4482",
      "DL1PD8303",
      "DL51EV1759",
      "DL1PD4878",
      "DL1PD7938",
      "DL51EV3792",
      "DL1PD6049",
      "DL51GD8568",
      "DL1PD7550",
      "DL1PD4123",
      "DL1PD8358",
      "DL51GD2216",
      "DL51GD4238",
      "DL51GD3757",
      "DL51EV3521"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL51GD3915",
      "DL1PD8763",
      "DL51EV3188",
      "DL1PD5820",
      "DL1PD5888",
      "DL1PD5883",
      "DL1PD5872",
      "DL51EV3319",
      "DL1PD6162",
      "DL1PD4371",
      "DL1PD8244",
      "DL1PE0678",
      "DL51GD2376",
      "DL1PD8401",
      "DL1PD5232"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL1PD5791",
      "DL51GD2223",
      "DL51EV3125",
      "DL1PE0564",
      "DL51GD4281",
      "DL1PD9196",
      "DL1PD8440",
      "DL1PD6035",
      "DL51EV0143",
      "DL1PD9592",
      "DL1PD8113",
      "DL51EV2525",
      "DL51EV4842",
      "DL51GD8936",
      "DL1PD8460"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL1PD5765",
      "DL1PD7554",
      "DL1PD4614",
      "DL51GD8664",
      "DL1PD7936",
      "DL51GD2937",
      "DL1PD8837",
      "DL1PD8902",
      "DL1PD8216",
      "DL51GD8512",
      "DL51EV3794",
      "DL1PD8180",
      "DL51GD2544",
      "DL1PD6422",
      "DL51EV3010"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL1PD4429",
      "DL1PD9546",
      "DL1PD5203",
      "DL51GD3174",
      "DL1PD8433",
      "DL1PD7400",
      "DL1PD8998",
      "DL1PD4092",
      "DL51GD2731",
      "DL51GD9218",
      "DL1PD4331",
      "DL51GD9040",
      "DL1PD4268",
      "DL1PD6446",
      "DL1PD9545"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL51GD3238",
      "DL1PD5479",
      "DL1PD6178",
      "DL51GD9093",
      "DL51GD2865",
      "DL1PD8281",
      "DL1PD4749",
      "DL51GD2964",
      "DL1PD4649",
      "DL51GD8588",
      "DL1PD4867",
      "DL1PD8288",
      "DL1PD7854",
      "DL51EV3263",
      "DL51GD8597"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL1PD5133",
      "DL1PD8184",
      "DL1PD7487",
      "DL1PD5735",
      "DL51GD2294",
      "DL1PD8324",
      "DL1PD7898",
      "DL51GD8948",
      "DL1PD7547",
      "DL51GD3421",
      "DL1PD7656",
      "DL51EV3739",
      "DL1PD5998",
      "DL1PD4787",
      "DL1PD5913"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL51GD3254",
      "DL1PD4838",
      "DL1PD8273",
      "DL1PD5230",
      "DL51EV1412",
      "DL1PD4973",
      "DL51GD9063",
      "DL51EV4022",
      "DL1PD5162",
      "DL1PD8386",
      "DL1PD8238",
      "DL1PD5948",
      "DL1PD5350",
      "DL51GD9056",
      "DL1PD5273"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL51EV3071",
      "DL1PD5342",
      "DL51GD2793",
      "DL1PD8253",
      "DL51EV3160",
      "DL51EV3117",
      "DL1PD6782",
      "DL1PD8450",
      "DL51GD8726",
      "DL51EV1784",
      "DL1PD5741",
      "DL51EV1633",
      "DL51GD2303",
      "DL51EV3300",
      "DL1PD4525"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL1PD8309",
      "DL51EV2556",
      "DL1PD8259",
      "DL51GD2297",
      "DL51GD2342",
      "DL51GD2969",
      "DL1PD9535",
      "DL1PD4338",
      "DL51GD2277",
      "DL1PD6014",
      "DL51EV3718",
      "DL1PD8797",
      "DL1PD5857",
      "DL1PD5914",
      "DL1PD4618"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL1PD5903",
      "DL1PD8227",
      "DL1PD8397",
      "DL1PD7530",
      "DL1PD5855",
      "DL1PD8437",
      "DL1PD4182",
      "DL1PD6451",
      "DL51GD2507",
      "DL1PD8351",
      "DL1PD5042",
      "DL51GD3260",
      "DL51GD2218",
      "DL1PD8283",
      "DL1PD6136"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL1PD6073",
      "DL1PD5276",
      "DL1PD5941",
      "DL1PD8855",
      "DL1PD8709",
      "DL1PD8280",
      "DL1PD5057",
      "DL51EV3036",
      "DL1PD8816",
      "DL1PD5861",
      "DL51GD3300",
      "DL51GD9644",
      "DL1PD5946",
      "DL51GD2599",
      "DL51EV2548"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL51EV9707",
      "DL51EV9652",
      "DL51EV9718",
      "DL51EV1826",
      "DL51EV2602",
      "DL51GD8531",
      "DL1PD5104",
      "DL51EV2551",
      "DL51EV9644",
      "DL51GD2635",
      "DL51EV1820",
      "DL51GD8719",
      "DL1PD5238",
      "DL51GD3155",
      "DL1PD5839"
    ]
  },
  {
    "operation_date": "2026-11-30",
    "vehicle_list": [
      "DL51GD8909",
      "DL1PD5450",
      "DL1PD8353"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL1PD4960",
      "DL1PD4844",
      "DL1PD4733",
      "DL1PD4778",
      "DL1PD4884",
      "DL51EV0829",
      "DL51GD3421",
      "DL51GD2303",
      "DL51GD2240",
      "DL51GD9678",
      "DL51GD9659",
      "DL1PD6060",
      "DL1PD5699",
      "DL1PD8762",
      "DL51EV3177"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL1PD5485",
      "DL1PD5761",
      "DL1PE0187",
      "DL51GD4061",
      "DL1PD4769",
      "DL51GD9554",
      "DL1PD6270",
      "DL51GD9033",
      "DL51EV3785",
      "DL1PD4188",
      "DL1PD5763",
      "DL1PD5681",
      "DL1PD8973",
      "DL1PD8241",
      "DL1PD5704"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL1PD4851",
      "DL1PD8344",
      "DL1PD4986",
      "DL1PD8210",
      "DL51GD9084",
      "DL51EV0674",
      "DL51GD3231",
      "DL1PD5124",
      "DL51GD2546",
      "DL51EV1740",
      "DL1PD8326",
      "DL1PD5515",
      "DL51GD9044",
      "DL51GD2321",
      "DL1PD8734"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL51EV3702",
      "DL51GD2038",
      "DL1PD6016",
      "DL51GD2285",
      "DL1PD5431",
      "DL51EV0816",
      "DL1PD9967",
      "DL1PD4842",
      "DL1PD5231",
      "DL51EV0884",
      "DL1PD5056",
      "DL51EV0298",
      "DL1PD4856",
      "DL51EV2583",
      "DL51EV2565"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL1PD6044",
      "DL1PD4803",
      "DL1PD6019",
      "DL51EV0447",
      "DL1PD5886",
      "DL51GD4210",
      "DL1PD4306",
      "DL1PD6693",
      "DL1PD5621",
      "DL1PD8821",
      "DL51GD9799",
      "DL1PD5468",
      "DL1PD5892",
      "DL51GD8935",
      "DL1PD5126"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL1PD5833",
      "DL1PD5995",
      "DL1PD4588",
      "DL1PD8222",
      "DL1PD6040",
      "DL51GD3132",
      "DL1PD5446",
      "DL51EV3195",
      "DL51EV3730",
      "DL1PD6943",
      "DL1PD4565",
      "DL1PD8334",
      "DL51GD9610",
      "DL51GD9565",
      "DL1PD8335"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL1PD5705",
      "DL1PE0359",
      "DL1PD5907",
      "DL1PD8319",
      "DL51EV2505",
      "DL51EV0123",
      "DL1PD8356",
      "DL51EV9703",
      "DL1PD5157",
      "DL1PD5871",
      "DL1PD5499",
      "DL1PD6062",
      "DL1PD9941",
      "DL1PD5452",
      "DL1PD4984"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL51GD2238",
      "DL51EV3791",
      "DL1PD5985",
      "DL1PD5112",
      "DL1PD6393",
      "DL1PD5098",
      "DL1PD8337",
      "DL1PD5644",
      "DL51GD2258",
      "DL1PD8243",
      "DL1PD4251",
      "DL1PD5614",
      "DL1PD8455",
      "DL51GD2239",
      "DL1PD7563"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL51GD9096",
      "DL1PD5938",
      "DL51EV0851",
      "DL1PD8295",
      "DL51GD9081",
      "DL51GD9074",
      "DL1PD8333",
      "DL51GD8576",
      "DL1PD4453",
      "DL51GD3300",
      "DL51EV3200",
      "DL51EV0491",
      "DL51GD8530",
      "DL1PD5514",
      "DL1PD8952"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL1PD7811",
      "DL1PD6110",
      "DL1PD5418",
      "DL1PD6450",
      "DL1PD4612",
      "DL1PD5838",
      "DL1PD5253",
      "DL1PD5698",
      "DL1PD4814",
      "DL51EV9769",
      "DL51EV3796",
      "DL1PD5088",
      "DL1PD6113",
      "DL1PD5025",
      "DL1PE0146"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL51EV3384",
      "DL51GD9057",
      "DL1PD6073",
      "DL51GD9029",
      "DL1PD6053",
      "DL51GD2694",
      "DL1PD7528",
      "DL51GD9079",
      "DL1PD6428",
      "DL51GD9068",
      "DL1PD6442",
      "DL1PD8369",
      "DL1PD4603",
      "DL51GD8532",
      "DL1PD5314"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL51EV0154",
      "DL51EV3864",
      "DL1PD4248",
      "DL1PD8208",
      "DL1PD4820",
      "DL1PD6453",
      "DL1PD8439",
      "DL1PD6125",
      "DL1PD4968",
      "DL51EV3551",
      "DL1PD7574",
      "DL1PE0102",
      "DL51GD8710",
      "DL1PD5997",
      "DL1PD7354"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL1PD7484",
      "DL51GD2984",
      "DL1PD5640",
      "DL1PD4832",
      "DL1PD6135",
      "DL1PE0129",
      "DL1PD7556",
      "DL51GD9663",
      "DL1PD8324",
      "DL51EV0408",
      "DL51GD8568",
      "DL1PD4760",
      "DL51GD9284",
      "DL51EV3045",
      "DL1PD5183"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL51GD9003",
      "DL51EV8699",
      "DL51GD8903",
      "DL1PD5129",
      "DL51EV9091",
      "DL1PD4648",
      "DL1PD5880",
      "DL51EV1722",
      "DL1PD5695",
      "DL1PD5686",
      "DL1PD5406",
      "DL1PD5991",
      "DL1PD4510",
      "DL1PD6157",
      "DL1PD5896"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL1PD5670",
      "DL1PD6877",
      "DL1PD6043",
      "DL51GD2289",
      "DL1PD8234",
      "DL1PD4674",
      "DL1PD5204",
      "DL1PD8544",
      "DL51GD9757",
      "DL51EV3572",
      "DL1PD5386",
      "DL51GD8686",
      "DL51GD4232",
      "DL1PD8466",
      "DL1PD8202"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL1PD5757",
      "DL1PD4352",
      "DL1PD6452",
      "DL1PD5302",
      "DL51GD2910",
      "DL51EV0895",
      "DL51GD8551",
      "DL1PD5932",
      "DL51GD2789",
      "DL1PD6117",
      "DL51GD8963",
      "DL51EV9931",
      "DL1PD9930",
      "DL1PD8271",
      "DL1PD8448"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL51EV3609",
      "DL1PD4663",
      "DL1PD8935",
      "DL51EV3182",
      "DL1PD5881",
      "DL51GD2554",
      "DL1PD5132",
      "DL1PD4676",
      "DL1PD6199",
      "DL1PD7990",
      "DL1PD6051",
      "DL1PD5954",
      "DL51EV0203",
      "DL51GD3348",
      "DL1PD7943"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL1PD5711",
      "DL1PD6011",
      "DL51EV3104",
      "DL51GD2249",
      "DL1PD7923",
      "DL1PD8943",
      "DL1PD6030",
      "DL51EV9794",
      "DL51GD2631",
      "DL1PD5076",
      "DL1PD4368",
      "DL1PD4284",
      "DL1PD8624",
      "DL1PE0113",
      "DL51EV3552"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL1PD6028",
      "DL51EV9986",
      "DL1PD8281",
      "DL1PD4882",
      "DL1PD4561",
      "DL1PD5432",
      "DL1PD8144",
      "DL51GD8726",
      "DL51GD2248",
      "DL1PD8379",
      "DL1PD5389",
      "DL51GD8911",
      "DL1PD9532",
      "DL1PD6065",
      "DL1PD5151"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL51GD9696",
      "DL1PD4747",
      "DL51GD3798",
      "DL1PD4697",
      "DL51GD3226",
      "DL51GD9013",
      "DL1PD8407",
      "DL1PD4855",
      "DL51GD9615",
      "DL1PD5712",
      "DL1PD8957",
      "DL51EV0184",
      "DL1PD4716",
      "DL1PD5573",
      "DL51EV3107"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL1PD4919",
      "DL1PD9778",
      "DL1PD5289",
      "DL51EV2030",
      "DL1PD6358",
      "DL1PD4210",
      "DL1PD5415",
      "DL1PD6050",
      "DL1PD4706",
      "DL1PD6034",
      "DL1PD5909",
      "DL1PD4321",
      "DL1PD9815",
      "DL1PD5325",
      "DL1PD5581"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL1PD8292",
      "DL1PD4608",
      "DL1PD8209",
      "DL51GD2966",
      "DL1PD8310",
      "DL1PD8360",
      "DL51EV0231",
      "DL1PD4194",
      "DL1PD5381",
      "DL1PD8504",
      "DL1PD5247",
      "DL1PD5786",
      "DL1PD6042",
      "DL51GD9097",
      "DL1PD8312"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL1PD5140",
      "DL1PD5315",
      "DL51GD9672",
      "DL1PD6738",
      "DL51EV4051",
      "DL1PD6219",
      "DL1PD6116",
      "DL51GD9047",
      "DL51EV2662",
      "DL1PD8321",
      "DL1PD4926",
      "DL51EV3948",
      "DL51GD9161",
      "DL51EV3626",
      "DL1PD6003"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL1PD9536",
      "DL1PD4256",
      "DL1PD8228",
      "DL1PD4506",
      "DL51GD3188",
      "DL51GD9032",
      "DL51GD9089",
      "DL51GD8417",
      "DL51EV2522",
      "DL1PD7554",
      "DL1PD5696",
      "DL1PD5895",
      "DL1PD4839",
      "DL1PD8304",
      "DL1PD6002"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL51GD3178",
      "DL51GD3148",
      "DL1PD8240",
      "DL51EV0955",
      "DL1PD8230",
      "DL1PD8421",
      "DL1PD5333",
      "DL1PD5882",
      "DL1PD7538",
      "DL1PD6708",
      "DL1PD8302",
      "DL1PD4221",
      "DL1PD7910",
      "DL1PD6017",
      "DL1PD4816"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL1PD5338",
      "DL51GD9099",
      "DL1PD8212",
      "DL51EV1548",
      "DL1PD4186",
      "DL1PD4319",
      "DL1PD4346",
      "DL1PD5161",
      "DL1PD8198",
      "DL51GD8998",
      "DL1PD7545",
      "DL1PD5634",
      "DL1PD6680",
      "DL1PD9656",
      "DL1PD6128"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL1PD5336",
      "DL51GD8919",
      "DL1PD4847",
      "DL1PD4989",
      "DL1PD8095",
      "DL51EV3950",
      "DL1PD8477",
      "DL51GD2283",
      "DL51GD8972",
      "DL51GD2246",
      "DL51GD9007",
      "DL1PD5836",
      "DL1PD8680",
      "DL1PD8287",
      "DL51GD9062"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL1PD4296",
      "DL1PD8285",
      "DL1PD7981",
      "DL51EV3034",
      "DL1PD5461",
      "DL1PD9560",
      "DL1PD5462",
      "DL1PD4602",
      "DL1PD6134",
      "DL51GD9040",
      "DL1PD8982",
      "DL1PD5649",
      "DL51GD2389",
      "DL1PD6101",
      "DL1PD4315"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL51EV0520",
      "DL1PD6004",
      "DL51GD3349",
      "DL1PD5340",
      "DL51EV2034",
      "DL1PD6129",
      "DL1PD8280",
      "DL1PD4950",
      "DL1PD9887",
      "DL1PD7617",
      "DL51GD1496",
      "DL1PD8207",
      "DL1PD6127",
      "DL1PD8252",
      "DL1PD5428"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL1PD7570",
      "DL1PD7622",
      "DL1PD6377",
      "DL1PD5470",
      "DL51GD9049",
      "DL1PD5083",
      "DL51GD2235",
      "DL1PD5942",
      "DL1PD8328",
      "DL1PD5908",
      "DL1PD4170",
      "DL1PD6137",
      "DL51EV3553",
      "DL51GD4237",
      "DL51GD9596"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL1PD5474",
      "DL1PD9938",
      "DL1PD4559",
      "DL1PD4891",
      "DL1PD6037",
      "DL1PD5777",
      "DL51EV3062",
      "DL51EV1865",
      "DL1PD6021",
      "DL51EV3122",
      "DL51EV3555",
      "DL1PD9259",
      "DL1PD4711",
      "DL51GD2243",
      "DL1PD6067"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL1PD4594",
      "DL1PD4591",
      "DL51GD2395",
      "DL51GD8784",
      "DL1PD8299",
      "DL51EV0830",
      "DL1PD5496",
      "DL1PD4749",
      "DL1PD6107",
      "DL1PD5937",
      "DL1PD7973",
      "DL1PD5445",
      "DL51GD8747",
      "DL1PD8974",
      "DL1PD4227"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL51GD2278",
      "DL1PD5135",
      "DL1PD4872",
      "DL1PD8723",
      "DL51EV1820",
      "DL1PD6870",
      "DL1PD5872",
      "DL1PD4623",
      "DL51GD4281",
      "DL51GD9063",
      "DL51GD9009",
      "DL51GD8942",
      "DL51GD8521",
      "DL51GD9017",
      "DL1PD4661"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL51EV0212",
      "DL51GD8681",
      "DL1PD6025",
      "DL1PD6470",
      "DL1PD5601",
      "DL51EV3741",
      "DL51GD8948",
      "DL1PD5137",
      "DL51EV0897",
      "DL51EV9631",
      "DL51EV0451",
      "DL51EV3245",
      "DL1PD4952",
      "DL1PD4330",
      "DL1PD7487"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL1PD5450",
      "DL51GD9060",
      "DL1PD4667",
      "DL1PD8236",
      "DL51GD2521",
      "DL51EV3165",
      "DL1PD6126",
      "DL51GD2550",
      "DL51GD9042",
      "DL51GD2385",
      "DL1PD4811",
      "DL1PD7945",
      "DL1PD4638",
      "DL51GD8676",
      "DL1PD7656"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL1PD9880",
      "DL1PD4948",
      "DL1PD6269",
      "DL1PD6006",
      "DL51EV9801",
      "DL1PD8330",
      "DL51EV9706",
      "DL1PD8217",
      "DL1PD5178",
      "DL1PD5211",
      "DL1PD5894",
      "DL51GD9094",
      "DL51GD8994",
      "DL1PD6158",
      "DL51GD9025"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL1PD5899",
      "DL51GD9055",
      "DL1PD5689",
      "DL51EV2571",
      "DL51GD2908",
      "DL1PD5395",
      "DL1PD5944",
      "DL1PD7546",
      "DL1PD6108",
      "DL1PD7533",
      "DL51GD2527",
      "DL51EV3170",
      "DL51EV1747",
      "DL51GD8597",
      "DL1PD6069"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL1PD4085",
      "DL51GD9092",
      "DL1PD4197",
      "DL1PD4742",
      "DL51EV3705",
      "DL51GD9622",
      "DL1PD7498",
      "DL1PD9005",
      "DL1PD4129",
      "DL51GD9021",
      "DL51GD8791",
      "DL1PD8348",
      "DL1PD8459",
      "DL1PD9025",
      "DL1PD9916"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL1PD7975",
      "DL51GD9576",
      "DL1PD7536",
      "DL1PD7933",
      "DL1PD5893",
      "DL51GD8549",
      "DL51EV3209",
      "DL1PD4633",
      "DL1PD5488",
      "DL51EV3708",
      "DL1PD8218",
      "DL1PD5229",
      "DL51GD2293",
      "DL1PD4776",
      "DL1PD8154"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL1PD4489",
      "DL51GD2315",
      "DL1PD6063",
      "DL1PD4780",
      "DL51GD2589",
      "DL1PD6038",
      "DL1PD5421",
      "DL1PD4684",
      "DL1PD6681",
      "DL1PD7941",
      "DL1PD8213",
      "DL1PD5912",
      "DL1PD5982",
      "DL51EV2602",
      "DL1PD5376"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL51GD2851",
      "DL1PD6178",
      "DL1PD4273",
      "DL51GD3329",
      "DL51GD2268",
      "DL51GD2689",
      "DL1PD5144",
      "DL1PD6049",
      "DL1PD5916",
      "DL1PD5278",
      "DL1PD5910",
      "DL51GD8936",
      "DL1PD5973",
      "DL1PD6046",
      "DL51EV1519"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL1PD6368",
      "DL1PD4369",
      "DL1PD5887",
      "DL1PD5330",
      "DL51GD3372",
      "DL51GD2979",
      "DL1PD4344",
      "DL1PD6005",
      "DL1PD5067",
      "DL1PD6123",
      "DL1PD8547",
      "DL1PD4913",
      "DL1PD4944",
      "DL51EV3592",
      "DL1PD5326"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL1PD4353",
      "DL1PD5925",
      "DL1PD5373",
      "DL1PD6164",
      "DL1PD7399",
      "DL1PD4334",
      "DL51GD2951",
      "DL1PD5154",
      "DL1PD5700",
      "DL1PD5287",
      "DL1PD4183",
      "DL51GD2691",
      "DL1PD5853",
      "DL1PD6061",
      "DL1PD5891"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL1PD9937",
      "DL1PD6008",
      "DL1PD6010",
      "DL1PD5959",
      "DL1PD5941",
      "DL1PD5242",
      "DL1PD5974",
      "DL1PD5943",
      "DL1PD6068",
      "DL1PD5889",
      "DL51EV9738",
      "DL1PD7754",
      "DL1PD5171",
      "DL1PD4993",
      "DL1PD5960"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL51GD3122",
      "DL1PD9626",
      "DL1PD4987",
      "DL1PD8773",
      "DL51EV3191",
      "DL1PD6088",
      "DL1PD5577",
      "DL1PD8959",
      "DL51GD3136",
      "DL51GD3114",
      "DL51EV3645",
      "DL51GD2964",
      "DL51GD3780",
      "DL51EV3117",
      "DL1PD5244"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL1PD5706",
      "DL1PD5190",
      "DL1PD5750",
      "DL1PD8185",
      "DL51GD4207",
      "DL51EV9796",
      "DL51EV2058",
      "DL1PD5667",
      "DL1PD5466",
      "DL1PD5771",
      "DL1PD4598",
      "DL51GD8606",
      "DL1PD4333",
      "DL51EV3560",
      "DL1PD4878"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL1PD8350",
      "DL1PD5753",
      "DL1PD5760",
      "DL1PD7502",
      "DL51GD2205",
      "DL1PD8269",
      "DL51GD2134",
      "DL1PD8522",
      "DL51GD3174",
      "DL51EV0438",
      "DL51GD8415",
      "DL1PD8742",
      "DL1PD8332",
      "DL1PD8307",
      "DL51EV3792"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL1PD8235",
      "DL1PD5391",
      "DL51GD9012",
      "DL1PE0661",
      "DL1PD4375",
      "DL51GD9093",
      "DL1PD5947",
      "DL51GD8523",
      "DL1PD5743",
      "DL51EV3790",
      "DL51GD2245",
      "DL51EV3343",
      "DL1PD9403",
      "DL1PD5945",
      "DL1PD5074"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL51GD3106",
      "DL51GD2914",
      "DL51EV3161",
      "DL1PD4302",
      "DL1PD6100",
      "DL1PD9414",
      "DL51GD2282",
      "DL51EV2514",
      "DL1PD5355",
      "DL51EV9888",
      "DL1PD4665",
      "DL1PD5218",
      "DL1PE0117",
      "DL51GD9014",
      "DL1PE0147"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL51GD2576",
      "DL51GD9022",
      "DL1PD8204",
      "DL1PD7568",
      "DL1PD8979",
      "DL1PD8472",
      "DL51EV1866",
      "DL51GD8525",
      "DL1PD8279",
      "DL1PD5475",
      "DL1PD9715",
      "DL51GD8692",
      "DL51GD9059",
      "DL1PD5199",
      "DL51GD2566"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL51EV3175",
      "DL51EV1778",
      "DL1PD8238",
      "DL1PD5950",
      "DL1PD8284",
      "DL1PD8060",
      "DL1PD9730",
      "DL51EV3878",
      "DL1PD8404",
      "DL51EV2043",
      "DL1PD8315",
      "DL1PD5273",
      "DL1PD8548",
      "DL51GD9077",
      "DL1PD8922"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL51EV3709",
      "DL51EV3721",
      "DL51GD2327",
      "DL51EV9779",
      "DL51GD8700",
      "DL51EV3118",
      "DL1PD4245",
      "DL1PD4659",
      "DL1PD9889",
      "DL1PD5479",
      "DL51EV3046",
      "DL1PD6316",
      "DL1PE0103",
      "DL51GD9075",
      "DL1PD4341"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL1PD9402",
      "DL1PD4131",
      "DL1PD8297",
      "DL51GD2323",
      "DL1PD5313",
      "DL1PD8359",
      "DL51EV3746",
      "DL1PD9985",
      "DL1PD8197",
      "DL51GD8698",
      "DL1PD8563",
      "DL1PE0641",
      "DL1PD8016",
      "DL1PD5975",
      "DL51EV0821"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL1PD8552",
      "DL1PD8562",
      "DL51GD8949",
      "DL51GD2906",
      "DL51GD3142",
      "DL51EV3014",
      "DL1PD4859",
      "DL51EV3718",
      "DL51GD8909",
      "DL51EV3940",
      "DL51GD2611",
      "DL1PD8433",
      "DL51GD2876",
      "DL1PD8245",
      "DL1PD8452"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL1PD5111",
      "DL51EV1723",
      "DL1PD9915",
      "DL1PD5816",
      "DL51EV0664",
      "DL51EV3377",
      "DL1PD8069",
      "DL1PD8944",
      "DL51EV3307",
      "DL1PD5276",
      "DL51GD2207",
      "DL1PD9525",
      "DL1PD8375",
      "DL51EV3242",
      "DL1PD5820"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL1PD5867",
      "DL1PD8296",
      "DL51EV3722",
      "DL1PD4429",
      "DL51GD2358",
      "DL1PD4857",
      "DL51GD8908",
      "DL1PD9546",
      "DL1PD8401",
      "DL1PD8535",
      "DL1PE0524",
      "DL51GD9726",
      "DL51GD9529",
      "DL51GD8924",
      "DL51GD2793"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL1PD4274",
      "DL51GD2944",
      "DL51GD2228",
      "DL1PD8940",
      "DL1PD7934",
      "DL51EV3031",
      "DL1PD4355",
      "DL1PD7937",
      "DL1PD9562",
      "DL51GD9056",
      "DL1PD4190",
      "DL1PD6796",
      "DL1PD8390",
      "DL1PD5259",
      "DL1PD8363"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL51EV3263",
      "DL51GD3345",
      "DL51GD3260",
      "DL51GD2276",
      "DL1PD4756",
      "DL1PD8355",
      "DL1PD8998",
      "DL1PD7547",
      "DL51GD3995",
      "DL1PD5316",
      "DL1PD5071",
      "DL51EV1439",
      "DL1PD9539",
      "DL1PD5203",
      "DL1PD8396"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL1PD6035",
      "DL1PD8180",
      "DL1PD9624",
      "DL51GD8928",
      "DL51GD8615",
      "DL51GD3111",
      "DL1PD4119",
      "DL51GD2975",
      "DL51GD9673",
      "DL1PD8215",
      "DL51GD3347",
      "DL51GD2692",
      "DL51EV3136",
      "DL51GD8993",
      "DL1PD8253"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL1PD4982",
      "DL51EV2581",
      "DL51EV1574",
      "DL1PD7854",
      "DL51GD8990",
      "DL1PD4331",
      "DL51GD9002",
      "DL1PD5342",
      "DL51GD3182",
      "DL51GD3186",
      "DL51GD2342",
      "DL1PD4973",
      "DL1PD5651",
      "DL1PD7534",
      "DL51EV3119"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL1PD5888",
      "DL1PD9957",
      "DL51EV3745",
      "DL1PD8231",
      "DL1PD9918",
      "DL1PD5143",
      "DL1PD5042",
      "DL1PD8358",
      "DL1PD9506",
      "DL51EV2022",
      "DL51GD2942",
      "DL1PD8244",
      "DL51GD2857",
      "DL51EV1543",
      "DL1PD7935"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL1PD7998",
      "DL1PD4528",
      "DL51GD2250",
      "DL1PD7544",
      "DL1PD8182",
      "DL51GD2313",
      "DL51GD2613",
      "DL1PD5194",
      "DL51GD2217",
      "DL1PD8276",
      "DL1PD5978",
      "DL51EV3226",
      "DL1PD6778",
      "DL1PD5005",
      "DL51EV3674"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL1PD7282",
      "DL51GD4249",
      "DL1PD7557",
      "DL1PD5262",
      "DL51EV3538",
      "DL51GD2520",
      "DL51GD8566",
      "DL51GD2952",
      "DL1PD5169",
      "DL1PD8883",
      "DL1PD6022",
      "DL1PD8226",
      "DL1PD5914",
      "DL1PD8826",
      "DL1PD5595"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL1PD8755",
      "DL1PD8353",
      "DL1PD7558",
      "DL1PD4402",
      "DL51GD2931",
      "DL1PD5843",
      "DL1PD4366",
      "DL1PD4668",
      "DL1PD5095",
      "DL1PD6173",
      "DL1PD5989",
      "DL51EV3537",
      "DL1PD5017",
      "DL1PD6154",
      "DL1PD5012"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL1PD5245",
      "DL51EV3541",
      "DL1PD5787",
      "DL1PD6446",
      "DL1PD5660",
      "DL1PD5883",
      "DL1PD5928",
      "DL1PD5331",
      "DL51GD3254",
      "DL1PD6451",
      "DL51EV9736",
      "DL1PD5120",
      "DL1PD5949",
      "DL1PD5327",
      "DL1PD5956"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL51EV1832",
      "DL51GD9247",
      "DL51GD8541",
      "DL1PD6772",
      "DL1PD5266",
      "DL51EV1855",
      "DL51GD8680",
      "DL51EV9707",
      "DL51GD8789",
      "DL51EV1806",
      "DL1PD5734",
      "DL51EV1871",
      "DL51GD8537",
      "DL1PD6722",
      "DL51EV1889"
    ]
  },
  {
    "operation_date": "2026-12-01",
    "vehicle_list": [
      "DL1PD6774",
      "DL51GD3318",
      "DL1PD9569",
      "DL1PD9093"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL1PD4960",
      "DL1PD4844",
      "DL1PD4884",
      "DL1PD4778",
      "DL51GD9678",
      "DL51GD9565",
      "DL51GD2303",
      "DL1PD4856",
      "DL51GD2363",
      "DL1PD5761",
      "DL1PD5699",
      "DL51GD9554",
      "DL1PD5992",
      "DL51GD4061",
      "DL1PD8729"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL1PD9948",
      "DL51GD3260",
      "DL1PD5076",
      "DL51GD2321",
      "DL51EV0447",
      "DL51GD9096",
      "DL1PD4769",
      "DL1PD4565",
      "DL51EV4022",
      "DL1PD8284",
      "DL51EV3156",
      "DL1PD5984",
      "DL1PE0134",
      "DL51EV0829",
      "DL51GD2979"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL1PD4842",
      "DL1PD6351",
      "DL51EV0851",
      "DL51EV1603",
      "DL1PD4986",
      "DL1PD8948",
      "DL1PD4188",
      "DL51GD9059",
      "DL51GD2245",
      "DL51EV0298",
      "DL1PD5515",
      "DL1PD8344",
      "DL51GD9615",
      "DL1PD8563",
      "DL1PD7924"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL51GD2285",
      "DL1PD6060",
      "DL51EV3701",
      "DL51EV3334",
      "DL1PD6016",
      "DL1PD7578",
      "DL1PD5431",
      "DL51EV3762",
      "DL1PD6428",
      "DL1PD4851",
      "DL1PD6025",
      "DL1PD6173",
      "DL51EV0184",
      "DL1PD5124",
      "DL1PD5231"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL1PD9940",
      "DL51GD2604",
      "DL51GD9799",
      "DL1PD4803",
      "DL51EV0884",
      "DL1PD5621",
      "DL51EV9718",
      "DL51GD3132",
      "DL1PD5025",
      "DL1PD4306",
      "DL1PD5221",
      "DL51EV3171",
      "DL1PD5705",
      "DL1PD8272",
      "DL51GD8935"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL1PD8778",
      "DL51EV3851",
      "DL1PD5499",
      "DL1PD5536",
      "DL51GD9029",
      "DL1PD8185",
      "DL1PD5157",
      "DL1PD5514",
      "DL51EV9987",
      "DL1PD5112",
      "DL1PD6943",
      "DL1PD5126",
      "DL51GD4281",
      "DL51EV3519",
      "DL1PD8455"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL1PD5997",
      "DL1PD4984",
      "DL1PD8884",
      "DL1PD5763",
      "DL1PD5930",
      "DL1PD6003",
      "DL51GD2258",
      "DL51GD3300",
      "DL1PD6015",
      "DL1PD5644",
      "DL1PD8252",
      "DL1PD8343",
      "DL1PD6062",
      "DL1PD8356",
      "DL1PD4251"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL1PD5985",
      "DL1PD6110",
      "DL1PD4612",
      "DL1PD8959",
      "DL51GD2239",
      "DL1PD5287",
      "DL1PD4248",
      "DL1PD5056",
      "DL51GD8576",
      "DL51GD9009",
      "DL1PD5452",
      "DL1PD5698",
      "DL51GD3924",
      "DL1PD5573",
      "DL1PD4950"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL1PD5938",
      "DL1PD7811",
      "DL51GD9659",
      "DL51GD9057",
      "DL1PD8195",
      "DL51GD9726",
      "DL1PD6053",
      "DL1PD8309",
      "DL51EV3307",
      "DL51GD9081",
      "DL1PD5190",
      "DL51EV3384",
      "DL1PD8357",
      "DL51GD8948",
      "DL1PD8376"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL51GD9033",
      "DL1PD8905",
      "DL1PD5253",
      "DL51GD2283",
      "DL51EV3741",
      "DL1PD6028",
      "DL51EV2505",
      "DL1PE0159",
      "DL51EV0897",
      "DL1PD8319",
      "DL51EV0830",
      "DL1PD4760",
      "DL1PD5898",
      "DL51GD9077",
      "DL51GD2554"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL1PD5681",
      "DL1PD6378",
      "DL1PD5838",
      "DL51EV0821",
      "DL51GD8467",
      "DL1PD9985",
      "DL1PD8369",
      "DL51GD2694",
      "DL51EV0850",
      "DL1PD6140",
      "DL1PE0199",
      "DL1PD5314",
      "DL1PD6453",
      "DL51EV8699",
      "DL51EV3108"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL51GD9663",
      "DL1PD4712",
      "DL1PD8439",
      "DL1PE0139",
      "DL1PD6123",
      "DL1PD5836",
      "DL1PD6838",
      "DL1PD8283",
      "DL1PD4672",
      "DL1PD5640",
      "DL51EV3770",
      "DL1PD8300",
      "DL1PD5183",
      "DL1PD4832",
      "DL1PD6125"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL1PD5236",
      "DL51GD8530",
      "DL1PD5975",
      "DL1PD4874",
      "DL51GD8710",
      "DL1PD8466",
      "DL51EV0895",
      "DL51GD2289",
      "DL51GD9596",
      "DL1PD5281",
      "DL1PD5695",
      "DL51EV3788",
      "DL1PD4968",
      "DL1PD4603",
      "DL51EV0231"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL51GD8525",
      "DL51GD2234",
      "DL1PD5406",
      "DL1PD8358",
      "DL1PD8520",
      "DL51GD9610",
      "DL1PD8257",
      "DL1PD5972",
      "DL1PD4378",
      "DL51GD2631",
      "DL1PD5129",
      "DL1PD6043",
      "DL1PD8228",
      "DL51EV1966",
      "DL1PD5977"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL51GD3348",
      "DL1PD4674",
      "DL51GD2789",
      "DL51GD9032",
      "DL1PD7487",
      "DL1PD4878",
      "DL1PD6877",
      "DL1PD8094",
      "DL1PD5204",
      "DL1PD5614",
      "DL1PD8326",
      "DL1PD5943",
      "DL1PD6011",
      "DL1PD8259",
      "DL1PD6113"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL51EV9863",
      "DL1PD4837",
      "DL51EV3179",
      "DL1PD8363",
      "DL1PD5132",
      "DL51GD9161",
      "DL1PD5880",
      "DL51EV0816",
      "DL1PD5896",
      "DL1PD5088",
      "DL1PD6068",
      "DL51GD9757",
      "DL51EV3552",
      "DL1PD4449",
      "DL1PD8592"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL51GD2984",
      "DL1PD4237",
      "DL1PD5302",
      "DL51EV3709",
      "DL1PD5757",
      "DL51EV9786",
      "DL51GD8686",
      "DL51GD2248",
      "DL1PD5899",
      "DL51GD2910",
      "DL1PD5670",
      "DL1PD8459",
      "DL1PD4352",
      "DL1PD5389",
      "DL1PD4663"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL1PD6117",
      "DL1PD8240",
      "DL51GD9017",
      "DL1PE0306",
      "DL1PD8857",
      "DL1PD7914",
      "DL1PD5686",
      "DL1PD8446",
      "DL51EV3376",
      "DL1PD8290",
      "DL51GD9063",
      "DL1PD5706",
      "DL1PD8273",
      "DL1PE0131",
      "DL1PD4368"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL1PD4280",
      "DL1PD7991",
      "DL1PD6019",
      "DL1PD8833",
      "DL1PD4753",
      "DL51EV9686",
      "DL51GD3971",
      "DL1PD6219",
      "DL51GD8911",
      "DL1PD8544",
      "DL1PD4919",
      "DL51GD8741",
      "DL1PD5151",
      "DL51GD4232",
      "DL1PD6065"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL1PD8280",
      "DL1PD4855",
      "DL1PD4284",
      "DL1PD4194",
      "DL51GD9622",
      "DL1PD5325",
      "DL1PD4716",
      "DL1PD6199",
      "DL1PD6358",
      "DL1PD6157",
      "DL1PD8826",
      "DL1PD4747",
      "DL51EV0491",
      "DL51GD2966",
      "DL1PD4882"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL51GD9025",
      "DL51EV2018",
      "DL1PD7501",
      "DL1PD5067",
      "DL1PD6034",
      "DL1PD5415",
      "DL51EV3168",
      "DL51GD3226",
      "DL51EV3790",
      "DL1PD4816",
      "DL1PD6128",
      "DL1PD4227",
      "DL1PD6129",
      "DL1PD6071",
      "DL1PD4256"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL1PD5909",
      "DL1PD8263",
      "DL1PD9483",
      "DL51GD9007",
      "DL51GD8551",
      "DL1PD8225",
      "DL1PD6042",
      "DL1PD4965",
      "DL1PD6030",
      "DL1PD5432",
      "DL51GD9060",
      "DL1PD8230",
      "DL1PD5381",
      "DL51EV3551",
      "DL51EV9747"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL1PD4327",
      "DL1PD4355",
      "DL51EV9754",
      "DL51EV3567",
      "DL1PD6442",
      "DL51GD2068",
      "DL1PD8522",
      "DL1PD4561",
      "DL51GD9003",
      "DL1PD9259",
      "DL1PD7956",
      "DL51GD2971",
      "DL1PD4221",
      "DL1PD6020",
      "DL51EV0408"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL1PD6450",
      "DL1PD7545",
      "DL1PD5696",
      "DL1PD5954",
      "DL1PD7546",
      "DL1PD6002",
      "DL1PD7547",
      "DL1PD5712",
      "DL1PD8528",
      "DL1PD5140",
      "DL1PD4648",
      "DL1PD5496",
      "DL1PD8757",
      "DL1PD5601",
      "DL1PD9669"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL1PD8189",
      "DL1PD4608",
      "DL1PD8450",
      "DL1PD8367",
      "DL51GD8417",
      "DL1PD5154",
      "DL51GD3500",
      "DL1PD4839",
      "DL1PD8212",
      "DL51EV3034",
      "DL1PD9698",
      "DL1PD4186",
      "DL51EV3155",
      "DL1PD6452",
      "DL51GD9062"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL51GD2279",
      "DL51GD3111",
      "DL1PD7973",
      "DL51GD9094",
      "DL1PD5247",
      "DL1PD5942",
      "DL51EV1782",
      "DL1PD6708",
      "DL1PD5161",
      "DL1PD9554",
      "DL1PD5333",
      "DL1PD8159",
      "DL1PD4602",
      "DL1PD7574",
      "DL51GD8993"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL1PD4346",
      "DL1PD8218",
      "DL1PD5338",
      "DL1PD8311",
      "DL51GD2240",
      "DL51GD8994",
      "DL1PD6101",
      "DL1PD8281",
      "DL1PD4847",
      "DL1PD6044",
      "DL51GD9021",
      "DL1PD6036",
      "DL51EV3107",
      "DL1PD4989",
      "DL51GD2148"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL51GD9088",
      "DL1PD5461",
      "DL1PD8337",
      "DL51EV2661",
      "DL1PD9486",
      "DL1PD5581",
      "DL51GD9049",
      "DL51GD2389",
      "DL51GD2521",
      "DL1PD4559",
      "DL51EV3733",
      "DL51GD9084",
      "DL1PD5336",
      "DL1PD4277",
      "DL1PD8304"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL51GD9093",
      "DL51EV2552",
      "DL1PD5462",
      "DL1PD6017",
      "DL51EV0520",
      "DL1PD7517",
      "DL1PD4315",
      "DL1PD5814",
      "DL1PD6067",
      "DL1PD6069",
      "DL1PD6134",
      "DL1PD6137",
      "DL51GD2530",
      "DL1PD5470",
      "DL1PD5649"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL1PD5135",
      "DL51GD2975",
      "DL51GD3134",
      "DL1PD6050",
      "DL1PD6127",
      "DL51GD2576",
      "DL1PD6377",
      "DL1PD4594",
      "DL1PD8276",
      "DL51EV3200",
      "DL1PD6107",
      "DL1PD4170",
      "DL51EV0212",
      "DL1PD4591",
      "DL51GD9031"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL1PD5908",
      "DL1PD4661",
      "DL51EV3126",
      "DL51GD9042",
      "DL51EV3062",
      "DL51GD8784",
      "DL1PD5910",
      "DL51EV0203",
      "DL51GD8588",
      "DL1PD5059",
      "DL1PD9506",
      "DL1PD8253",
      "DL51GD9099",
      "DL1PD9957",
      "DL1PD8821"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL1PD8458",
      "DL51GD9696",
      "DL1PD5872",
      "DL1PD5864",
      "DL1PD4793",
      "DL1PD4638",
      "DL51GD8756",
      "DL51EV3541",
      "DL1PD6037",
      "DL51GD2527",
      "DL51GD8998",
      "DL1PD5021",
      "DL1PD4085",
      "DL1PD9968",
      "DL1PD5450"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL51GD8942",
      "DL1PD8003",
      "DL1PD4872",
      "DL1PD5430",
      "DL51GD9079",
      "DL1PD4749",
      "DL1PD4676",
      "DL1PD5474",
      "DL1PD8413",
      "DL51GD2278",
      "DL1PD5137",
      "DL1PD8342",
      "DL1PD5211",
      "DL51EV3245",
      "DL1PD4453"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL1PD5933",
      "DL1PD9975",
      "DL1PD6698",
      "DL1PD8244",
      "DL1PD6038",
      "DL51EV3574",
      "DL51GD9092",
      "DL1PD8379",
      "DL51EV9736",
      "DL1PD4197",
      "DL51EV1849",
      "DL51GD9519",
      "DL1PD6269",
      "DL1PD9539",
      "DL1PD8577"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL51GD1496",
      "DL1PD7987",
      "DL51GD8936",
      "DL1PD8297",
      "DL51EV3036",
      "DL1PD6006",
      "DL1PD4463",
      "DL51GD9014",
      "DL51EV3721",
      "DL51GD8919",
      "DL1PD5643",
      "DL1PD6097",
      "DL1PD5894",
      "DL51GD9044",
      "DL1PD4633"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL51EV3185",
      "DL1PD4811",
      "DL51GD8768",
      "DL1PD7354",
      "DL51EV9760",
      "DL1PD8180",
      "DL51GD2908",
      "DL1PD6451",
      "DL1PD6766",
      "DL1PD4129",
      "DL51GD8972",
      "DL1PD5778",
      "DL51GD2385",
      "DL1PD7552",
      "DL1PD5395"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL51GD9013",
      "DL1PD5889",
      "DL51GD8568",
      "DL51EV1548",
      "DL51GD9075",
      "DL1PD7486",
      "DL1PD6820",
      "DL1PD5944",
      "DL51EV3573",
      "DL51EV0154",
      "DL1PD4820",
      "DL1PD4330",
      "DL51GD8963",
      "DL51GD8415",
      "DL51GD9055"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL1PD5178",
      "DL1PD5278",
      "DL51GD8974",
      "DL1PD5488",
      "DL1PD8552",
      "DL1PD5780",
      "DL1PD7533",
      "DL1PD5704",
      "DL51EV3722",
      "DL1PD5229",
      "DL1PD9005",
      "DL51GD9002",
      "DL1PD4742",
      "DL1PD6270",
      "DL1PD7554"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL1PD8334",
      "DL51EV1507",
      "DL1PD5913",
      "DL51EV8682",
      "DL51GD2520",
      "DL1PD8441",
      "DL1PD5376",
      "DL51GD2692",
      "DL1PD4636",
      "DL51GD2857",
      "DL1PD4891",
      "DL1PD4489",
      "DL1PD8197",
      "DL1PD6126",
      "DL1PD4913"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL1PD6177",
      "DL51GD2276",
      "DL51GD2197",
      "DL1PD5936",
      "DL1PD5418",
      "DL1PD5340",
      "DL1PD4267",
      "DL1PD5661",
      "DL51GD9097",
      "DL51GD3318",
      "DL51GD2230",
      "DL51EV3100",
      "DL1PD5912",
      "DL51EV9848",
      "DL1PD8306"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL1PD6008",
      "DL1PD6072",
      "DL51EV1855",
      "DL1PD6061",
      "DL1PD9939",
      "DL1PD5881",
      "DL1PD5962",
      "DL1PD6393",
      "DL1PD7866",
      "DL51GD2383",
      "DL1PD7556",
      "DL1PD9895",
      "DL1PD5801",
      "DL1PD6005",
      "DL1PD4600"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL1PD9023",
      "DL1PD4779",
      "DL1PD5911",
      "DL1PD4344",
      "DL1PD4853",
      "DL1PD5940",
      "DL1PD8721",
      "DL1PD4697",
      "DL1PD4944",
      "DL1PD4281",
      "DL51EV1715",
      "DL1PD5923",
      "DL51GD8584",
      "DL1PD8116",
      "DL51GD3148"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL51GD3221",
      "DL1PD6116",
      "DL1PD5380",
      "DL1PD5995",
      "DL1PD6178",
      "DL1PD5882",
      "DL1PD4339",
      "DL51GD3170",
      "DL1PD5925",
      "DL1PD5895",
      "DL1PD5274",
      "DL1PD6089",
      "DL1PD6108",
      "DL1PD5583",
      "DL1PD5012"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL1PD4506",
      "DL1PD5959",
      "DL1PD5373",
      "DL1PD5906",
      "DL1PD5194",
      "DL1PD5142",
      "DL1PD5485",
      "DL1PD5577",
      "DL1PD6046",
      "DL1PD8443",
      "DL1PD4639",
      "DL51GD3122",
      "DL1PD8760",
      "DL51EV2585",
      "DL1PE0485"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL1PD9886",
      "DL51EV1704",
      "DL1PD4358",
      "DL1PD5886",
      "DL1PD6680",
      "DL51EV3377",
      "DL1PD9896",
      "DL51GD2991",
      "DL51GD3114",
      "DL1PD8207",
      "DL1PD4604",
      "DL1PD5149",
      "DL51GD2610",
      "DL1PD5914",
      "DL1PD4479"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL1PD8946",
      "DL1PD6234",
      "DL1PD8550",
      "DL1PD5753",
      "DL51EV2525",
      "DL51GD8594",
      "DL51EV3176",
      "DL51EV2022",
      "DL1PD7491",
      "DL1PD4598",
      "DL51GD2205",
      "DL1PD5507",
      "DL1PD5657",
      "DL1PD5893",
      "DL1PD4987"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL1PD5667",
      "DL1PD5391",
      "DL1PD8736",
      "DL51EV1865",
      "DL1PD8354",
      "DL51GD2920",
      "DL51EV9703",
      "DL51GD8692",
      "DL51GD2562",
      "DL51GD8600",
      "DL1PD9670",
      "DL1PD8307",
      "DL1PE0187",
      "DL51EV0438",
      "DL1PD5932"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL51EV3172",
      "DL1PD4857",
      "DL1PD5596",
      "DL1PD5218",
      "DL1PD5802",
      "DL51GD8516",
      "DL1PD9956",
      "DL51EV3554",
      "DL1PD8279",
      "DL51GD9050",
      "DL1PD7499",
      "DL1PD6284",
      "DL1PD9514",
      "DL51EV3138",
      "DL51GD2249"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL51GD8535",
      "DL1PD8210",
      "DL1PD4665",
      "DL1PD8204",
      "DL51EV3878",
      "DL1PD5875",
      "DL51GD9529",
      "DL1PD6168",
      "DL1PD7530",
      "DL1PD4245",
      "DL1PD5075",
      "DL51EV2560",
      "DL51GD2365",
      "DL1PD6753",
      "DL1PD8854"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL51GD3115",
      "DL51EV3609",
      "DL1PD5946",
      "DL51GD2282",
      "DL1PD6160",
      "DL51GD2944",
      "DL1PD8892",
      "DL51EV9605",
      "DL1PD8303",
      "DL51GD3174",
      "DL1PD4922",
      "DL1PD8238",
      "DL51GD4270",
      "DL1PD8293",
      "DL51GD9056"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL1PD8440",
      "DL51GD2260",
      "DL1PD7570",
      "DL51EV1882",
      "DL1PD7885",
      "DL1PD5920",
      "DL51GD9284",
      "DL1PD4743",
      "DL1PD5036",
      "DL51EV3106",
      "DL51GD3283",
      "DL1PD8457",
      "DL1PD8837",
      "DL51GD2323",
      "DL1PD5928"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL1PD4659",
      "DL1PD9905",
      "DL51GD2257",
      "DL51EV9983",
      "DL51GD3105",
      "DL1PD8057",
      "DL1PD8243",
      "DL1PD8019",
      "DL1PD5313",
      "DL1PD5199",
      "DL1PD8233",
      "DL1PD9557",
      "DL1PD8269",
      "DL51GD9629",
      "DL1PD5106"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL51GD8672",
      "DL1PD9952",
      "DL1PD7929",
      "DL1PD9898",
      "DL51EV3521",
      "DL1PD6001",
      "DL1PD8426",
      "DL51EV0143",
      "DL1PD4859",
      "DL1PD7950",
      "DL51EV2519",
      "DL51EV3655",
      "DL51GD8933",
      "DL1PD4970",
      "DL1PD5479"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL1PD8235",
      "DL1PD5813",
      "DL51EV3864",
      "DL51GD2635",
      "DL51GD9068",
      "DL1PD8603",
      "DL1PD8535",
      "DL51EV3193",
      "DL51GD2876",
      "DL51GD9672",
      "DL51GD9089",
      "DL1PD5951",
      "DL1PD5133",
      "DL1PD8725",
      "DL51GD4100"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL1PD7534",
      "DL51GD8924",
      "DL51GD2244",
      "DL51GD8615",
      "DL1PD5999",
      "DL1PD9679",
      "DL51GD4249",
      "DL51GD4210",
      "DL1PD7528",
      "DL1PD4623",
      "DL51GD3372",
      "DL1PD8288",
      "DL51GD3182",
      "DL1PD5343",
      "DL51GD2345"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL1PD5839",
      "DL1PD8324",
      "DL1PD9559",
      "DL1PD5083",
      "DL1PD4605",
      "DL1PD7978",
      "DL1PD4273",
      "DL1PD4429",
      "DL1PD6049",
      "DL1PD9596",
      "DL1PD5259",
      "DL1PD9544",
      "DL1PD5876",
      "DL1PD5445",
      "DL51GD4277"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL1PD7918",
      "DL51GD2987",
      "DL51GD9040",
      "DL1PD4646",
      "DL51GD2851",
      "DL1PD8296",
      "DL1PD5203",
      "DL51EV0495",
      "DL51EV9885",
      "DL51GD2690",
      "DL1PD6823",
      "DL51EV3223",
      "DL51EV1727",
      "DL1PD8215",
      "DL51GD2228"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL51EV3150",
      "DL51GD2327",
      "DL1PD4992",
      "DL1PD9534",
      "DL1PD8119",
      "DL1PD8471",
      "DL1PD9056",
      "DL51GD9047",
      "DL1PD6162",
      "DL51EV1897",
      "DL51GD8790",
      "DL51GD8664",
      "DL1PD4331",
      "DL51EV2686",
      "DL51EV4118"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL1PD5858",
      "DL51EV3122",
      "DL1PD4484",
      "DL1PD5735",
      "DL1PD7535",
      "DL1PD8361",
      "DL1PD9820",
      "DL1PD5978",
      "DL1PD5949",
      "DL1PD5976",
      "DL1PD7684",
      "DL1PD8321",
      "DL1PD9951",
      "DL1PD4655",
      "DL1PD5337"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL51EV3674",
      "DL51EV3071",
      "DL1PD8184",
      "DL51GD3400",
      "DL51GD8505",
      "DL1PD7542",
      "DL1PD5857",
      "DL1PD5468",
      "DL1PD8202",
      "DL1PD4982",
      "DL1PD8182",
      "DL51GD2942",
      "DL1PD5653",
      "DL1PD8333",
      "DL51EV1729"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL1PD8231",
      "DL51GD8928",
      "DL51EV3737",
      "DL51GD2507",
      "DL1PD7557",
      "DL1PD8360",
      "DL51EV3549",
      "DL1PD6470",
      "DL1PD5342",
      "DL1PD8417",
      "DL1PD5960",
      "DL1PD7564",
      "DL1PD8793",
      "DL1PD4867",
      "DL51EV1117"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL51EV3104",
      "DL51GD2202",
      "DL51EV1665",
      "DL51GD3916",
      "DL1PD8082",
      "DL51GD2207",
      "DL1PD4555",
      "DL1PD5428",
      "DL51GD2959",
      "DL1PD5068",
      "DL51GD2534",
      "DL51GD2653",
      "DL1PD8410",
      "DL1PD6070",
      "DL1PD4366"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL1PD5877",
      "DL51EV2892",
      "DL1PD7514",
      "DL1PD5947",
      "DL1PD8330",
      "DL51EV9800",
      "DL1PD5974",
      "DL1PD5916",
      "DL1PD8320",
      "DL1PE0460",
      "DL1PD5042",
      "DL1PD4402",
      "DL1PD4282",
      "DL1PD9854",
      "DL1PD5887"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL51GD8412",
      "DL51GD8760",
      "DL1PD8425",
      "DL1PD8694",
      "DL1PD5242",
      "DL1PD5217",
      "DL1PD6166",
      "DL1PD8817",
      "DL1PD8355",
      "DL1PD5760",
      "DL1PD5400",
      "DL1PD5883",
      "DL1PD8429",
      "DL1PD5897",
      "DL51EV3204"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL1PD5941",
      "DL51GD9098",
      "DL51EV1827",
      "DL1PD6695",
      "DL51GD8795",
      "DL51EV2600",
      "DL1PD5983",
      "DL51GD8622",
      "DL51EV2548",
      "DL51EV1840",
      "DL1PD6722",
      "DL51GD3365",
      "DL51EV9724",
      "DL51EV1844",
      "DL51GD8700"
    ]
  },
  {
    "operation_date": "2026-12-02",
    "vehicle_list": [
      "DL51EV9931",
      "DL51GD3143",
      "DL51EV9615",
      "DL1PD6368"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL1PD4960",
      "DL1PD5067",
      "DL1PD4856",
      "DL1PD4884",
      "DL1PD4778",
      "DL51EV0829",
      "DL51GD2321",
      "DL51GD2991",
      "DL51GD9659",
      "DL1PD9655",
      "DL1PD5992",
      "DL51GD3231",
      "DL51GD2303",
      "DL51EV0674",
      "DL51GD9576"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL1PD8753",
      "DL1PD9941",
      "DL1PD4769",
      "DL51GD4061",
      "DL51EV0895",
      "DL51EV1536",
      "DL51EV3184",
      "DL1PD5984",
      "DL51EV3596",
      "DL1PD6060",
      "DL51GD9799",
      "DL1PD9414",
      "DL1PD5190",
      "DL1PD8204",
      "DL51EV3772"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL1PD4188",
      "DL51EV0830",
      "DL51GD2604",
      "DL1PD7578",
      "DL1PD8195",
      "DL1PD4986",
      "DL1PD5221",
      "DL1PD4851",
      "DL51GD8998",
      "DL1PD5761",
      "DL1PD5699",
      "DL1PD5681",
      "DL1PD5704",
      "DL1PD5124",
      "DL51GD9084"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL1PD9986",
      "DL1PD4842",
      "DL1PD7491",
      "DL1PD5886",
      "DL51EV3199",
      "DL51GD2979",
      "DL1PD6016",
      "DL1PD7884",
      "DL51GD2315",
      "DL1PD4565",
      "DL51EV0816",
      "DL51EV3733",
      "DL51EV9709",
      "DL1PD6168",
      "DL51GD9663"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL51EV0447",
      "DL1PD5892",
      "DL1PD4878",
      "DL1PD6019",
      "DL1PD5705",
      "DL51GD2546",
      "DL1PD5025",
      "DL1PD4306",
      "DL51EV0884",
      "DL1PD8939",
      "DL1PD5112",
      "DL1PD5468",
      "DL1PD5644",
      "DL51EV3107",
      "DL1PD5255"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL51GD8935",
      "DL1PD6351",
      "DL1PD8270",
      "DL1PD6116",
      "DL51EV3715",
      "DL51EV9987",
      "DL1PD8361",
      "DL1PD6044",
      "DL51GD3300",
      "DL51GD2148",
      "DL51GD9615",
      "DL1PD8251",
      "DL51EV0298",
      "DL1PD9259",
      "DL1PD5499"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL51GD9565",
      "DL1PD5995",
      "DL51GD9596",
      "DL51EV3171",
      "DL1PD5997",
      "DL51GD4210",
      "DL51GD3400",
      "DL1PD5126",
      "DL1PD6110",
      "DL1PD8210",
      "DL1PD6829",
      "DL1PD6062",
      "DL51EV3503",
      "DL51EV0897",
      "DL1PD6025"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL1PD5514",
      "DL1PD5833",
      "DL1PD8356",
      "DL1PD5389",
      "DL1PD8250",
      "DL1PD7533",
      "DL1PD8349",
      "DL51GD9726",
      "DL1PD4251",
      "DL1PD6113",
      "DL1PD5938",
      "DL51GD9519",
      "DL51EV3193",
      "DL1PD6015",
      "DL51GD2239"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL1PD5907",
      "DL1PD5098",
      "DL51GD2258",
      "DL1PD5452",
      "DL1PD5857",
      "DL1PD4984",
      "DL1PD4950",
      "DL1PD4248",
      "DL51EV0123",
      "DL1PD4612",
      "DL1PD5446",
      "DL1PD5838",
      "DL51GD9081",
      "DL1PD4872",
      "DL1PD8455"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL1PD5573",
      "DL1PD8333",
      "DL1PD8959",
      "DL1PD4284",
      "DL1PD6053",
      "DL51EV3922",
      "DL51EV0438",
      "DL51GD8576",
      "DL1PE0139",
      "DL1PD7811",
      "DL51GD9093",
      "DL51GD2554",
      "DL1PD5698",
      "DL51EV3200",
      "DL1PD5253"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL1PD8241",
      "DL51GD2694",
      "DL1PD4760",
      "DL1PD8269",
      "DL1PD6046",
      "DL51GD2984",
      "DL51EV0184",
      "DL1PD5640",
      "DL1PE0181",
      "DL1PD6028",
      "DL1PE0515",
      "DL1PD6378",
      "DL51EV3788",
      "DL51GD9541",
      "DL1PD8369"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL1PD5614",
      "DL1PD8031",
      "DL1PD5314",
      "DL1PD8309",
      "DL1PD8439",
      "DL1PD9514",
      "DL1PE0176",
      "DL1PD4674",
      "DL51GD8530",
      "DL51GD9063",
      "DL51EV8680",
      "DL1PD4685",
      "DL51EV3761",
      "DL1PD8450",
      "DL1PD9887"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL51GD4232",
      "DL1PD5183",
      "DL1PD8392",
      "DL51GD8954",
      "DL1PD6453",
      "DL1PD4672",
      "DL1PD4687",
      "DL51EV2585",
      "DL1PD8215",
      "DL1PD6043",
      "DL51GD8909",
      "DL51GD9099",
      "DL1PD6442",
      "DL1PD8466",
      "DL51GD8728"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL51GD2249",
      "DL51GD9206",
      "DL1PD5943",
      "DL51GD9044",
      "DL1PD5132",
      "DL1PD6125",
      "DL51EV8681",
      "DL1PD5231",
      "DL51EV3016",
      "DL1PD5896",
      "DL1PD5192",
      "DL51GD9757",
      "DL1PD6877",
      "DL1PD5621",
      "DL51GD2289"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL1PD8335",
      "DL1PD4968",
      "DL1PD5287",
      "DL51GD2631",
      "DL1PD5406",
      "DL1PD8226",
      "DL1PD6428",
      "DL1PD6136",
      "DL1PD8379",
      "DL1PD5695",
      "DL51GD9031",
      "DL51EV9888",
      "DL51EV0408",
      "DL1PD5670",
      "DL51GD2389"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL1PD5536",
      "DL1PD5880",
      "DL1PD5302",
      "DL1PD6068",
      "DL1PD5272",
      "DL51EV2522",
      "DL51GD2910",
      "DL1PD6117",
      "DL1PD5711",
      "DL1PD7361",
      "DL51EV3850",
      "DL1PD4352",
      "DL51EV9693",
      "DL51GD9284",
      "DL1PD6011"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL1PD5975",
      "DL51GD3348",
      "DL51GD8948",
      "DL1PD8445",
      "DL51GD8686",
      "DL1PD5757",
      "DL1PD4603",
      "DL1PD5325",
      "DL1PD4277",
      "DL1PD5088",
      "DL1PD4712",
      "DL1PD5797",
      "DL51GD2254",
      "DL1PD5204",
      "DL1PD5236"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL1PD4629",
      "DL1PD8347",
      "DL1PD4648",
      "DL1PD9612",
      "DL1PD4788",
      "DL51EV0451",
      "DL51EV3708",
      "DL1PD8520",
      "DL1PD6065",
      "DL51GD3743",
      "DL1PD8182",
      "DL1PD8418",
      "DL1PD5432",
      "DL51GD9622",
      "DL1PD8252"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL51GD9672",
      "DL1PD4321",
      "DL1PE0113",
      "DL51EV3750",
      "DL1PD6071",
      "DL1PD4369",
      "DL1PD6422",
      "DL51GD9079",
      "DL1PD8258",
      "DL1PD4716",
      "DL1PD5936",
      "DL1PD9906",
      "DL1PD5485",
      "DL1PD5932",
      "DL51GD3226"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL1PD6157",
      "DL51GD9014",
      "DL1PD5151",
      "DL51EV9719",
      "DL1PD4882",
      "DL1PD9532",
      "DL1PD6034",
      "DL51EV3188",
      "DL1PD4855",
      "DL1PD9435",
      "DL1PD4919",
      "DL1PD8259",
      "DL1PD4561",
      "DL51GD3991",
      "DL1PD4697"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL1PD7501",
      "DL1PD8257",
      "DL51GD2966",
      "DL1PD4816",
      "DL1PD9967",
      "DL1PD6128",
      "DL1PD4256",
      "DL1PD7988",
      "DL1PD8231",
      "DL1PD4831",
      "DL1PD8428",
      "DL1PD8281",
      "DL1PD6129",
      "DL51GD8911",
      "DL1PD5281"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL1PD4272",
      "DL1PD4608",
      "DL51GD2971",
      "DL51GD9610",
      "DL1PD8134",
      "DL51GD8681",
      "DL1PD8401",
      "DL51GD2294",
      "DL1PD4315",
      "DL1PD7554",
      "DL1PD6002",
      "DL1PD6709",
      "DL1PD7881",
      "DL1PD6358",
      "DL1PD6042"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL1PD4361",
      "DL51GD8551",
      "DL51EV3158",
      "DL1PD5349",
      "DL1PD8299",
      "DL1PD5899",
      "DL1PD6050",
      "DL51EV4173",
      "DL1PD6452",
      "DL1PD6450",
      "DL1PD5247",
      "DL51GD2906",
      "DL1PD5415",
      "DL1PD6030",
      "DL1PD8240"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL51GD9092",
      "DL51GD8417",
      "DL1PD5712",
      "DL51EV2531",
      "DL51EV2501",
      "DL1PD5144",
      "DL51GD9089",
      "DL1PD4186",
      "DL51EV2662",
      "DL51GD9161",
      "DL1PD8534",
      "DL1PD4344",
      "DL1PD5909",
      "DL51EV3319",
      "DL1PD5340"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL1PD5973",
      "DL51EV8669",
      "DL1PD4929",
      "DL1PD6003",
      "DL1PD8273",
      "DL51GD2692",
      "DL1PD6069",
      "DL1PD8184",
      "DL51GD9529",
      "DL1PD9496",
      "DL1PD4750",
      "DL1PD8837",
      "DL1PD8331",
      "DL1PD8458",
      "DL1PD6017"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL1PD5581",
      "DL51GD3347",
      "DL51EV0212",
      "DL51EV0851",
      "DL1PD6708",
      "DL1PD8313",
      "DL1PD5634",
      "DL1PD5942",
      "DL1PD8351",
      "DL1PD4355",
      "DL51GD8963",
      "DL1PD7650",
      "DL1PD4346",
      "DL1PD8212",
      "DL1PD8376"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL1PD8321",
      "DL1PD5882",
      "DL1PD8358",
      "DL1PD4170",
      "DL1PD5696",
      "DL1PD5338",
      "DL51GD9074",
      "DL1PD7981",
      "DL1PD8887",
      "DL51GD2240",
      "DL51GD9033",
      "DL51EV3034",
      "DL1PD6137",
      "DL1PD5154",
      "DL1PD9656"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL1PD4367",
      "DL1PD5836",
      "DL1PD6134",
      "DL51GD2279",
      "DL1PD5461",
      "DL51GD8994",
      "DL51GD2789",
      "DL1PD4989",
      "DL51GD9017",
      "DL1PD9820",
      "DL1PD6101",
      "DL1PD4847",
      "DL1PD6108",
      "DL51GD9075",
      "DL51EV3117"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL1PD6154",
      "DL1PD4594",
      "DL1PD5157",
      "DL51EV0520",
      "DL1PD6035",
      "DL51GD9003",
      "DL1PD5381",
      "DL51GD2376",
      "DL1PD6067",
      "DL1PD5462",
      "DL1PD9960",
      "DL1PD5649",
      "DL1PD5135",
      "DL1PD8337",
      "DL51GD2530"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL51EV1766",
      "DL51GD2583",
      "DL1PD8255",
      "DL1PD5470",
      "DL51GD8903",
      "DL51EV4022",
      "DL1PD4559",
      "DL1PD4676",
      "DL1PD5161",
      "DL51EV3741",
      "DL1PD9569",
      "DL1PD5428",
      "DL51EV1849",
      "DL1PD5083",
      "DL51EV3553"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL1PD4602",
      "DL1PD4661",
      "DL1PD4221",
      "DL51EV3062",
      "DL1PD5908",
      "DL1PD6377",
      "DL1PD8233",
      "DL1PD6107",
      "DL51EV3108",
      "DL51GD9097",
      "DL51GD9012",
      "DL1PD5821",
      "DL1PD4591",
      "DL1PD5278",
      "DL1PD8334"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL1PD6037",
      "DL1PD9528",
      "DL1PD7983",
      "DL1PD8499",
      "DL51GD9696",
      "DL51EV1926",
      "DL51GD9032",
      "DL1PD9576",
      "DL51GD2278",
      "DL51GD8942",
      "DL1PD8703",
      "DL51EV3245",
      "DL1PD8236",
      "DL1PD5450",
      "DL51GD9042"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL51GD2285",
      "DL1PD4839",
      "DL1PD4463",
      "DL51GD8919",
      "DL1PD8229",
      "DL1PD4844",
      "DL1PD6199",
      "DL1PD4803",
      "DL1PD8413",
      "DL1PD6021",
      "DL1PD4330",
      "DL51GD8568",
      "DL51EV9092",
      "DL1PD5137",
      "DL1PD5445"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL1PD7987",
      "DL51GD9057",
      "DL51GD9025",
      "DL1PD4085",
      "DL51GD8917",
      "DL1PD8740",
      "DL51GD2260",
      "DL51GD9094",
      "DL1PD7870",
      "DL1PD6234",
      "DL1PD5894",
      "DL1PD8471",
      "DL51GD2223",
      "DL51EV3122",
      "DL51EV9707"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL51EV9770",
      "DL1PD6038",
      "DL1PD9918",
      "DL51GD2216",
      "DL1PD8330",
      "DL1PD6693",
      "DL1PD8297",
      "DL1PD5819",
      "DL1PD7934",
      "DL1PD6006",
      "DL1PD6135",
      "DL1PD4706",
      "DL1PD4811",
      "DL1PD4723",
      "DL1PD8296"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL51GD2385",
      "DL1PD7526",
      "DL51GD8409",
      "DL51EV0154",
      "DL1PD7854",
      "DL51EV3573",
      "DL1PD4197",
      "DL51GD9056",
      "DL51EV3645",
      "DL51EV0821",
      "DL51EV1765",
      "DL1PD4638",
      "DL51EV0491",
      "DL1PD4633",
      "DL51EV0231"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL1PD5395",
      "DL1PD7545",
      "DL1PD4891",
      "DL51GD8411",
      "DL51GD9062",
      "DL1PD8885",
      "DL1PD5872",
      "DL1PD4129",
      "DL51EV3516",
      "DL1PD7354",
      "DL1PD5178",
      "DL1PD6063",
      "DL51GD8924",
      "DL51GD2527",
      "DL1PD4749"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL1PD5326",
      "DL1PD5376",
      "DL1PD8924",
      "DL51GD8993",
      "DL1PD6127",
      "DL1PD8342",
      "DL1PD6012",
      "DL51GD2908",
      "DL51GD9554",
      "DL1PD5488",
      "DL1PD4742",
      "DL1PD6270",
      "DL51EV9848",
      "DL51EV3039",
      "DL51EV3730"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL1PD9774",
      "DL1PD4776",
      "DL1PD5229",
      "DL1PD5910",
      "DL51GD8700",
      "DL51GD8467",
      "DL1PD9141",
      "DL51GD9055",
      "DL1PD7568",
      "DL1PD8541",
      "DL51GD2610",
      "DL51GD2297",
      "DL51GD8739",
      "DL51EV3230",
      "DL51GD8512"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL1PD5330",
      "DL1PD4944",
      "DL1PD4913",
      "DL51GD2951",
      "DL51EV3782",
      "DL1PD4667",
      "DL1PD8103",
      "DL1PD4926",
      "DL1PD7574",
      "DL1PD6126",
      "DL1PD6173",
      "DL51GD2507",
      "DL51GD2757",
      "DL51GD9096",
      "DL1PD6738"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL1PD5912",
      "DL51EV1862",
      "DL51GD3500",
      "DL1PD4453",
      "DL1PD5710",
      "DL51GD2690",
      "DL1PD6008",
      "DL1PD6393",
      "DL1PD6451",
      "DL1PD7978",
      "DL1PD6077",
      "DL1PD5895",
      "DL1PD7564",
      "DL1PD5923",
      "DL51EV1496"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL1PD5333",
      "DL1PD5337",
      "DL1PD5110",
      "DL1PD8344",
      "DL1PD5911",
      "DL1PD4600",
      "DL1PD5952",
      "DL1PD6020",
      "DL1PD5017",
      "DL1PD4353",
      "DL1PD5076",
      "DL1PD6005",
      "DL1PD5935",
      "DL1PD5937",
      "DL1PD5949"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL1PD8343",
      "DL1PD4489",
      "DL1PD5928",
      "DL1PD5951",
      "DL1PD4280",
      "DL1PD5418",
      "DL51GD3308",
      "DL1PD4210",
      "DL1PD4351",
      "DL1PD5853",
      "DL1PD5315",
      "DL1PD5607",
      "DL1PD5927",
      "DL51GD2016",
      "DL1PD5959"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL51GD2959",
      "DL1PD9880",
      "DL1PD4532",
      "DL1PD5638",
      "DL1PD4506",
      "DL1PD6073",
      "DL1PD6144",
      "DL1PD5129",
      "DL1PD5246",
      "DL1PD6142",
      "DL1PD6010",
      "DL1PD5578",
      "DL1PD5515",
      "DL51GD2857",
      "DL1PE0185"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL51GD3122",
      "DL51GD2584",
      "DL1PD8773",
      "DL51EV1439",
      "DL51GD3221",
      "DL51GD2964",
      "DL1PD5947",
      "DL51GD2825",
      "DL1PE0246",
      "DL1PD4588",
      "DL51GD4270",
      "DL51EV1725",
      "DL1PD7570",
      "DL51EV3358",
      "DL51GD3134"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL1PE0283",
      "DL1PD4604",
      "DL51EV3766",
      "DL51EV3851",
      "DL1PD4793",
      "DL1PD5706",
      "DL1PD4375",
      "DL1PD5667",
      "DL1PD8307",
      "DL1PD8228",
      "DL51EV3167",
      "DL1PD8328",
      "DL51GD2623",
      "DL51EV3549",
      "DL1PD5357"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL51EV1622",
      "DL1PD4598",
      "DL51GD9077",
      "DL51GD2123",
      "DL1PD4665",
      "DL51GD2259",
      "DL1PD8435",
      "DL1PD5074",
      "DL1PD8320",
      "DL1PD5284",
      "DL1PE0661",
      "DL51EV3674",
      "DL1PD5391",
      "DL1PD8505",
      "DL51GD2358"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL51GD8415",
      "DL51GD9049",
      "DL1PD8362",
      "DL51GD8692",
      "DL51GD2862",
      "DL1PD8632",
      "DL1PE0330",
      "DL51GD8600",
      "DL51GD8549",
      "DL1PD6470",
      "DL51GD9029",
      "DL51GD9678",
      "DL1PE0129",
      "DL51GD2252",
      "DL1PD4333"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL1PD4925",
      "DL1PD8284",
      "DL51EV3152",
      "DL51GD9021",
      "DL1PD8185",
      "DL1PD5218",
      "DL51GD8590",
      "DL51EV3950",
      "DL51GD9048",
      "DL1PD9957",
      "DL1PD8384",
      "DL1PD5312",
      "DL51EV3141",
      "DL51EV9742",
      "DL51EV3535"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL1PD6061",
      "DL1PD8302",
      "DL1PD4637",
      "DL51GD8525",
      "DL1PD5974",
      "DL1PD5343",
      "DL51GD9013",
      "DL51GD2282",
      "DL51EV3746",
      "DL1PD6097",
      "DL1PD9921",
      "DL1PD8139",
      "DL1PD9557",
      "DL51GD3188",
      "DL1PD8303"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL51GD3146",
      "DL1PD5305",
      "DL1PD7622",
      "DL51EV9605",
      "DL1PD9899",
      "DL1PD4211",
      "DL1PD8314",
      "DL1PD9965",
      "DL51EV3156",
      "DL1PE0172",
      "DL51GD8719",
      "DL51GD3737",
      "DL51GD8599",
      "DL1PE0540",
      "DL51GD3345"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL51GD2323",
      "DL1PD4623",
      "DL1PD8638",
      "DL1PD8377",
      "DL1PD8234",
      "DL1PE0613",
      "DL1PD6783",
      "DL1PD5167",
      "DL1PD4659",
      "DL1PD8094",
      "DL1PD8375",
      "DL51GD8908",
      "DL1PD8230",
      "DL51GD2110",
      "DL1PD5860"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL51GD8756",
      "DL1PD6004",
      "DL51EV0203",
      "DL1PD8725",
      "DL1PD5313",
      "DL1PD8446",
      "DL1PD8290",
      "DL1PE0198",
      "DL1PD7966",
      "DL1PD4337",
      "DL51EV3172",
      "DL1PD4859",
      "DL1PD8449",
      "DL51GD2246",
      "DL51GD2345"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL51GD8768",
      "DL1PD5273",
      "DL1PD6269",
      "DL1PD9980",
      "DL51GD2280",
      "DL1PD6174",
      "DL1PD8180",
      "DL1PD5725",
      "DL51EV3690",
      "DL51GD3798",
      "DL1PD9640",
      "DL51EV2514",
      "DL1PD8046",
      "DL1PD8213",
      "DL51EV3177"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL1PD5133",
      "DL1PD8709",
      "DL51GD2793",
      "DL51EV1764",
      "DL51GD2642",
      "DL1PD8312",
      "DL51EV0538",
      "DL51EV8685",
      "DL1PD5939",
      "DL1PD6179",
      "DL1PD9625",
      "DL51GD2068",
      "DL51EV1887",
      "DL1PD6066",
      "DL1PD4126"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL1PE0506",
      "DL51GD2613",
      "DL1PD8198",
      "DL1PD5120",
      "DL1PD4868",
      "DL1PD9542",
      "DL1PD9058",
      "DL1PD4237",
      "DL51GD2207",
      "DL1PD8552",
      "DL1PD8443",
      "DL51GD9060",
      "DL1PD8739",
      "DL1PD5259",
      "DL51GD8979"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL51GD3780",
      "DL1PD8276",
      "DL1PD5203",
      "DL1PD9523",
      "DL1PD5263",
      "DL1PD4970",
      "DL51GD8698",
      "DL1PD7937",
      "DL51EV0143",
      "DL1PD8625",
      "DL1PD7556",
      "DL1PD7399",
      "DL1PD4429",
      "DL1PD9574",
      "DL1PD8729"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL51GD8615",
      "DL1PD8332",
      "DL51GD4237",
      "DL51GD2536",
      "DL1PD4331",
      "DL51GD2310",
      "DL1PD7177",
      "DL1PD5816",
      "DL51GD8537",
      "DL51EV2060",
      "DL1PD7546",
      "DL51EV3175",
      "DL1PD8855",
      "DL1PD8459",
      "DL1PD9047"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL51GD9288",
      "DL51EV3014",
      "DL1PD7536",
      "DL51GD3260",
      "DL1PD8327",
      "DL1PD5888",
      "DL1PD4642",
      "DL51GD3365",
      "DL51EV1779",
      "DL51EV9706",
      "DL1PD4982",
      "DL51EV3793",
      "DL1PD8350",
      "DL1PD5877",
      "DL51GD2202"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL1PD7326",
      "DL1PD8263",
      "DL51GD2969",
      "DL51GD8972",
      "DL1PD8271",
      "DL51EV3207",
      "DL51GD2653",
      "DL1PD7534",
      "DL1PD4670",
      "DL1PD6089",
      "DL51GD3182",
      "DL1PD5342",
      "DL51GD2643",
      "DL1PD6947",
      "DL1PD7487"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL51EV3282",
      "DL1PD5871",
      "DL1PD5474",
      "DL51GD2737",
      "DL1PD9929",
      "DL51EV3705",
      "DL1PD9964",
      "DL51GD2395",
      "DL1PD7482",
      "DL1PD5979",
      "DL51EV2892",
      "DL1PD5948",
      "DL1PD6996",
      "DL1PD8285",
      "DL1PD8363"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL1PD8245",
      "DL51EV1728",
      "DL51GD2298",
      "DL1PD6014",
      "DL51GD2548",
      "DL1PD8359",
      "DL1PD8368",
      "DL51EV1574",
      "DL1PD4843",
      "DL51GD2248",
      "DL51GD2731",
      "DL1PD4245",
      "DL51GD2203",
      "DL51GD2313",
      "DL1PD9145"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL1PD8323",
      "DL51GD3295",
      "DL1PD5941",
      "DL1PD8324",
      "DL1PD8316",
      "DL51GD2920",
      "DL1PD7552",
      "DL1PD5991",
      "DL1PD5041",
      "DL1PD5914",
      "DL1PD5059",
      "DL1PD6178",
      "DL1PD6045",
      "DL1PD5717",
      "DL1PD4226"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL1PD8417",
      "DL1PD5890",
      "DL1PD6164",
      "DL51EV3249",
      "DL1PD7486",
      "DL51EV9074",
      "DL1PD6140",
      "DL1PD5930",
      "DL1PD8279",
      "DL1PD5588",
      "DL1PD6079",
      "DL1PD5583",
      "DL1PD4223",
      "DL1PD4282",
      "DL51EV8682"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL1PD4987",
      "DL1PD6680",
      "DL51EV1805",
      "DL51EV3789",
      "DL51GD9607",
      "DL51GD8541",
      "DL51EV9755",
      "DL51EV1820",
      "DL51GD8672",
      "DL1PD6123",
      "DL51EV2644",
      "DL1PD6722",
      "DL51GD8622",
      "DL51EV9721",
      "DL51GD8784"
    ]
  },
  {
    "operation_date": "2026-12-03",
    "vehicle_list": [
      "DL51GD3206",
      "DL51EV2661",
      "DL51GD8710",
      "DL1PD4503",
      "DL51GD2641",
      "DL51EV1855",
      "DL51EV9730"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL1PD4960",
      "DL1PD4844",
      "DL1PD4884",
      "DL1PD4778",
      "DL51GD2303",
      "DL1PD5992",
      "DL51GD9596",
      "DL51GD2240",
      "DL51GD3221",
      "DL1PD9772",
      "DL51GD9663",
      "DL1PD5699",
      "DL1PD6060",
      "DL1PD5761",
      "DL1PD5204"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL51GD2321",
      "DL1PD4769",
      "DL51EV0829",
      "DL51GD9576",
      "DL51GD4061",
      "DL1PD5681",
      "DL51EV4173",
      "DL51EV0212",
      "DL51EV1778",
      "DL1PD5984",
      "DL1PD7938",
      "DL1PD5704",
      "DL1PD5076",
      "DL1PD4188",
      "DL51GD9799"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL1PD7526",
      "DL51EV1536",
      "DL51GD2345",
      "DL1PD7650",
      "DL1PD5124",
      "DL1PD7533",
      "DL1PD9882",
      "DL51EV0203",
      "DL51EV0447",
      "DL1PD9403",
      "DL1PD4986",
      "DL1PD6428",
      "DL1PD7622",
      "DL1PD6016",
      "DL1PD4565"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL1PD5056",
      "DL51EV3377",
      "DL51GD3208",
      "DL51EV0816",
      "DL1PD7926",
      "DL51EV3910",
      "DL1PD4851",
      "DL1PD4872",
      "DL51GD9565",
      "DL51EV3536",
      "DL1PD6044",
      "DL51EV0897",
      "DL1PD5431",
      "DL1PD5221",
      "DL1PD5098"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL51GD2226",
      "DL1PD9937",
      "DL1PD5621",
      "DL1PD4856",
      "DL51GD9672",
      "DL51GD2876",
      "DL1PD5437",
      "DL1PD8270",
      "DL51GD8935",
      "DL1PD6708",
      "DL51GD2694",
      "DL1PD5468",
      "DL51EV9987",
      "DL1PD6351",
      "DL1PD5995"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL51GD4281",
      "DL51EV0895",
      "DL1PD6470",
      "DL51GD9075",
      "DL1PD7546",
      "DL1PD8734",
      "DL51GD9678",
      "DL1PD5126",
      "DL1PD6110",
      "DL1PD6116",
      "DL51GD2642",
      "DL1PD6019",
      "DL1PD5907",
      "DL1PD4306",
      "DL51EV4080"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL1PD5892",
      "DL51EV3045",
      "DL1PD5157",
      "DL1PD5112",
      "DL1PD6015",
      "DL1PD8258",
      "DL1PD5644",
      "DL51GD2239",
      "DL1PD7354",
      "DL1PD5997",
      "DL1PD7554",
      "DL1PD5514",
      "DL1PD8284",
      "DL51GD9622",
      "DL1PD5833"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL51GD9012",
      "DL1PD6025",
      "DL1PD9259",
      "DL1PD5287",
      "DL1PD6062",
      "DL51EV3655",
      "DL51GD2283",
      "DL51GD2258",
      "DL51GD4042",
      "DL1PD5886",
      "DL1PD5985",
      "DL1PD8976",
      "DL51EV3384",
      "DL51GD9659",
      "DL1PD5446"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL1PD5452",
      "DL1PD4378",
      "DL51GD9055",
      "DL1PD7656",
      "DL1PD8455",
      "DL1PD6053",
      "DL1PD8333",
      "DL51GD9081",
      "DL51GD8576",
      "DL1PD4984",
      "DL51GD9077",
      "DL1PD5499",
      "DL1PD8973",
      "DL1PD7811",
      "DL51GD9074"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL1PD8922",
      "DL1PD5705",
      "DL1PD6943",
      "DL1PD5838",
      "DL1PD4612",
      "DL51GD8949",
      "DL51EV3177",
      "DL51EV2505",
      "DL1PD5386",
      "DL1PD9922",
      "DL1PD5253",
      "DL1PD4550",
      "DL1PD8729",
      "DL1PE0159",
      "DL1PD4832"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL1PD8425",
      "DL1PD4248",
      "DL1PD8443",
      "DL1PD4950",
      "DL1PD6442",
      "DL1PD5698",
      "DL1PD6125",
      "DL1PD6453",
      "DL1PD4803",
      "DL1PD5614",
      "DL1PD4275",
      "DL51EV0154",
      "DL51GD4232",
      "DL51EV0651",
      "DL1PD8324"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL1PD4251",
      "DL1PD6028",
      "DL1PD5938",
      "DL51EV0491",
      "DL51EV3883",
      "DL1PE0176",
      "DL1PD8036",
      "DL51GD8994",
      "DL1PD8439",
      "DL1PD6136",
      "DL1PD6451",
      "DL1PD4760",
      "DL1PD5640",
      "DL1PD4344",
      "DL51GD8530"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL1PD6422",
      "DL1PD8236",
      "DL51GD8532",
      "DL51EV3193",
      "DL51EV0851",
      "DL1PE0199",
      "DL1PD8466",
      "DL1PD5236",
      "DL51EV1887",
      "DL1PD5314",
      "DL51GD9757",
      "DL51GD2249",
      "DL51EV3730",
      "DL1PD8359",
      "DL51GD9088"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL51GD9044",
      "DL1PD4674",
      "DL1PD5695",
      "DL1PD7361",
      "DL1PD8331",
      "DL51GD2289",
      "DL51GD2984",
      "DL1PD4663",
      "DL51EV8680",
      "DL1PD5183",
      "DL51EV3788",
      "DL1PD4968",
      "DL1PD9734",
      "DL1PD6020",
      "DL1PD5406"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL51EV0231",
      "DL1PD5670",
      "DL51GD3111",
      "DL51GD8590",
      "DL1PD5272",
      "DL1PD6450",
      "DL1PD5025",
      "DL1PD5129",
      "DL51GD9615",
      "DL1PD4500",
      "DL1PD6833",
      "DL1PD4321",
      "DL1PD6043",
      "DL1PD5711",
      "DL51GD8681"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL1PD8230",
      "DL51GD2218",
      "DL1PD5896",
      "DL1PD4497",
      "DL1PD6128",
      "DL51EV2060",
      "DL51EV9656",
      "DL1PD8180",
      "DL1PD6011",
      "DL1PD6117",
      "DL51GD2910",
      "DL1PD8213",
      "DL1PD6068",
      "DL51EV3572",
      "DL1PD5302"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL1PD8592",
      "DL1PD5880",
      "DL1PD4352",
      "DL1PD9468",
      "DL1PD4687",
      "DL1PD8855",
      "DL51EV3562",
      "DL1PD7545",
      "DL51EV3378",
      "DL1PD4603",
      "DL1PD4685",
      "DL1PD5774",
      "DL1PD8195",
      "DL51GD9049",
      "DL1PD7915"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL51EV0830",
      "DL1PD4277",
      "DL51GD3924",
      "DL1PD8114",
      "DL1PD5333",
      "DL1PD5088",
      "DL51GD8963",
      "DL1PD5757",
      "DL1PD5432",
      "DL1PD6157",
      "DL1PD5515",
      "DL1PD4608",
      "DL51GD3348",
      "DL1PD4855",
      "DL51EV3950"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL51GD8911",
      "DL1PE0113",
      "DL1PD4369",
      "DL1PD8472",
      "DL1PD4882",
      "DL51GD9284",
      "DL1PD6065",
      "DL1PD8290",
      "DL51GD9042",
      "DL1PD5325",
      "DL1PD8190",
      "DL1PD4554",
      "DL51EV9648",
      "DL1PD6358",
      "DL51EV0884"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL51GD2527",
      "DL1PD9760",
      "DL1PD8837",
      "DL1PD6067",
      "DL51EV3160",
      "DL51GD2966",
      "DL51GD8680",
      "DL51GD2110",
      "DL51GD9059",
      "DL1PD4697",
      "DL1PD5496",
      "DL1PD5151",
      "DL1PD8209",
      "DL1PD7552",
      "DL1PD5712"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL1PD8228",
      "DL1PD8184",
      "DL1PD4648",
      "DL1PD4919",
      "DL1PD4706",
      "DL1PD5281",
      "DL1PD4561",
      "DL51GD8924",
      "DL1PD4816",
      "DL1PD8431",
      "DL1PD6063",
      "DL51GD9610",
      "DL1PD6002",
      "DL1PD6042",
      "DL1PD9820"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL1PD4788",
      "DL1PD5975",
      "DL1PD8245",
      "DL51GD9097",
      "DL1PD4256",
      "DL1PD4284",
      "DL51EV3581",
      "DL1PD5909",
      "DL51GD2643",
      "DL1PD4929",
      "DL1PD8243",
      "DL1PD6709",
      "DL1PD5377",
      "DL1PD8314",
      "DL1PD6219"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL1PD8357",
      "DL1PD6378",
      "DL51EV3106",
      "DL1PD6129",
      "DL1PD5247",
      "DL51GD3318",
      "DL1PD8075",
      "DL1PD5932",
      "DL1PD8481",
      "DL51GD8551",
      "DL1PD8632",
      "DL1PD6006",
      "DL1PD4186",
      "DL1PD5323",
      "DL1PD5836"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL1PD8552",
      "DL51GD2363",
      "DL1PD4361",
      "DL1PD6452",
      "DL1PD8335",
      "DL51EV3626",
      "DL51GD9092",
      "DL1PD5696",
      "DL1PD4716",
      "DL51EV9736",
      "DL51GD9161",
      "DL51GD9089",
      "DL51GD2971",
      "DL1PD6030",
      "DL1PD9544"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL1PD5415",
      "DL1PD5349",
      "DL51GD2254",
      "DL1PD8240",
      "DL51GD3349",
      "DL1PD5381",
      "DL1PD8321",
      "DL51GD3148",
      "DL1PD6050",
      "DL1PD7918",
      "DL1PD6069",
      "DL1PD5634",
      "DL1PD5154",
      "DL1PD4839",
      "DL1PD5942"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL1PD8315",
      "DL1PD4367",
      "DL51EV4177",
      "DL1PD6034",
      "DL51GD8903",
      "DL1PD7547",
      "DL1PD6003",
      "DL1PD8185",
      "DL1PD5067",
      "DL51EV2030",
      "DL1PD6137",
      "DL51GD8541",
      "DL1PD4315",
      "DL1PD5583",
      "DL51EV3021"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL51EV1774",
      "DL51GD8917",
      "DL1PD8709",
      "DL51GD9040",
      "DL1PD7563",
      "DL51GD9696",
      "DL1PD4847",
      "DL1PD5101",
      "DL51GD8998",
      "DL1PD6017",
      "DL1PD5161",
      "DL51GD8919",
      "DL1PD4170",
      "DL1PD9656",
      "DL51EV3516"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL51GD8942",
      "DL1PD6134",
      "DL51EV9718",
      "DL1PD8351",
      "DL1PD8202",
      "DL51EV3034",
      "DL51GD2238",
      "DL1PD8276",
      "DL51GD9057",
      "DL1PD5913",
      "DL1PD8215",
      "DL1PD8356",
      "DL1PD4989",
      "DL1PD5461",
      "DL51GD9017"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL1PD6127",
      "DL1PD5462",
      "DL51GD3170",
      "DL1PD9534",
      "DL1PD6101",
      "DL51GD9079",
      "DL1PD5974",
      "DL1PD4594",
      "DL51GD2851",
      "DL51EV0520",
      "DL51GD2521",
      "DL1PD4346",
      "DL1PD5428",
      "DL1PD5470",
      "DL1PD5450"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL1PD8231",
      "DL1PD8263",
      "DL51GD2789",
      "DL1PD6753",
      "DL51GD9529",
      "DL1PD5340",
      "DL51GD3729",
      "DL1PD6037",
      "DL51EV3062",
      "DL51EV1758",
      "DL51EV3155",
      "DL1PD8360",
      "DL1PD4676",
      "DL1PD5135",
      "DL1PD5649"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL51GD9099",
      "DL1PD5941",
      "DL51GD9013",
      "DL1PD4559",
      "DL1PD8252",
      "DL1PD8300",
      "DL1PD8625",
      "DL1PD6107",
      "DL51GD9063",
      "DL1PD6377",
      "DL1PD4591",
      "DL51GD2857",
      "DL1PD5882",
      "DL1PD4280",
      "DL1PD8182"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL51GD8993",
      "DL51GD2583",
      "DL51EV3016",
      "DL1PD5083",
      "DL1PD8448",
      "DL1PD5445",
      "DL1PD8909",
      "DL1PD9906",
      "DL1PD4842",
      "DL1PD4661",
      "DL1PD5174",
      "DL1PD4602",
      "DL51GD9062",
      "DL1PD9548",
      "DL51GD8467"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL1PD4750",
      "DL1PD6123",
      "DL1PD6021",
      "DL1PD5146",
      "DL1PD6154",
      "DL1PD5814",
      "DL51EV3126",
      "DL1PD9484",
      "DL51GD9007",
      "DL1PD8458",
      "DL1PD4463",
      "DL1PD5884",
      "DL1PD4453",
      "DL1PD9984",
      "DL1PD6799"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL1PD4330",
      "DL1PD8413",
      "DL51GD2298",
      "DL51GD9009",
      "DL51GD2253",
      "DL1PD8609",
      "DL51GD9094",
      "DL1PD5137",
      "DL1PD4712",
      "DL1PD8217",
      "DL1PD8251",
      "DL51GD9014",
      "DL51GD9096",
      "DL1PD9908",
      "DL51GD9031"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL51GD8768",
      "DL51GD9084",
      "DL1PD8311",
      "DL1PD6038",
      "DL1PD4085",
      "DL51GD9003",
      "DL51EV2544",
      "DL1PD5588",
      "DL1PD4638",
      "DL1PD6108",
      "DL51EV3245",
      "DL1PD6722",
      "DL51GD8784",
      "DL1PD8379",
      "DL1PD5872"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL1PD5373",
      "DL1PD4141",
      "DL1PD4948",
      "DL51GD2385",
      "DL1PD5895",
      "DL1PD4965",
      "DL51EV9659",
      "DL51EV3739",
      "DL1PD8330",
      "DL1PD5418",
      "DL51EV9735",
      "DL1PD5178",
      "DL1PD7937",
      "DL1PD7557",
      "DL1PD6135"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL1PD5843",
      "DL1PD5376",
      "DL1PD5330",
      "DL1PD6792",
      "DL1PD5936",
      "DL1PD4129",
      "DL51EV3555",
      "DL51EV1763",
      "DL51GD8948",
      "DL1PD5944",
      "DL51GD9047",
      "DL51GD1496",
      "DL1PD6811",
      "DL1PD6269",
      "DL1PD4811"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL1PD4633",
      "DL51EV0143",
      "DL1PD6046",
      "DL1PD6089",
      "DL51EV0298",
      "DL1PD8362",
      "DL51EV0821",
      "DL51GD8584",
      "DL51EV2574",
      "DL1PD8694",
      "DL51EV2600",
      "DL51GD2504",
      "DL1PD5910",
      "DL1PD4742",
      "DL1PD5395"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL1PD6041",
      "DL1PD5488",
      "DL51GD8933",
      "DL1PD4776",
      "DL51EV1679",
      "DL51GD3500",
      "DL1PD5581",
      "DL1PD5229",
      "DL51GD9025",
      "DL51EV2501",
      "DL51GD2908",
      "DL1PD8522",
      "DL51EV3197",
      "DL1PD9527",
      "DL51GD9206"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL51EV3573",
      "DL51GD9033",
      "DL1PD4355",
      "DL1PD6270",
      "DL1PD8917",
      "DL1PD8218",
      "DL1PD9902",
      "DL1PD5949",
      "DL1PD7491",
      "DL51GD2230",
      "DL1PD6008",
      "DL1PD5881",
      "DL51GD2610",
      "DL51EV3210",
      "DL1PD5912"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL1PD4926",
      "DL1PD4600",
      "DL1PD8288",
      "DL1PD4891",
      "DL51EV3138",
      "DL51GD2358",
      "DL1PD8553",
      "DL51GD2250",
      "DL1PD4913",
      "DL1PD8344",
      "DL1PD5473",
      "DL1PD4878",
      "DL51GD8417",
      "DL51GD2217",
      "DL1PD6368"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL1PD6756",
      "DL1PD4747",
      "DL1PD5316",
      "DL51GD2278",
      "DL51GD2691",
      "DL1PD5948",
      "DL1PD7455",
      "DL1PD5940",
      "DL1PD4340",
      "DL51EV1519",
      "DL51GD2987",
      "DL1PD5337",
      "DL1PD5536",
      "DL1PD5979",
      "DL1PD6446"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL1PD5943",
      "DL51GD8525",
      "DL1PD5877",
      "DL1PD6005",
      "DL1PD5989",
      "DL1PD4317",
      "DL1PD4944",
      "DL1PD4327",
      "DL1PD5911",
      "DL1PD5211",
      "DL1PD5327",
      "DL1PD5952",
      "DL1PD5127",
      "DL51GD2653",
      "DL1PD8004"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL1PD5305",
      "DL1PD5558",
      "DL1PD5883",
      "DL1PD9954",
      "DL1PD6401",
      "DL1PD6104",
      "DL1PD4319",
      "DL1PD7536",
      "DL51EV3218",
      "DL1PD6071",
      "DL1PD6144",
      "DL1PD4281",
      "DL1PD4368",
      "DL1PD8382",
      "DL1PD5937"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL1PD5194",
      "DL1PD6178",
      "DL1PD6172",
      "DL1PD6014",
      "DL1PD4482",
      "DL1PD6097",
      "DL1PD4639",
      "DL51GD2790",
      "DL51GD2825",
      "DL51GD2537",
      "DL51GD3122",
      "DL51GD2604",
      "DL51EV2522",
      "DL1PE0121",
      "DL1PD4375"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL1PD4588",
      "DL1PD5485",
      "DL51EV9773",
      "DL51EV3574",
      "DL1PD8755",
      "DL1PD6465",
      "DL1PD8961",
      "DL1PD4358",
      "DL51GD2964",
      "DL51GD4270",
      "DL51EV1722",
      "DL51GD2228",
      "DL1PD4604",
      "DL1PD8285",
      "DL51EV2058"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL51EV3747",
      "DL1PD8287",
      "DL1PD9670",
      "DL1PD8378",
      "DL51GD2235",
      "DL51EV3796",
      "DL51EV1706",
      "DL1PD8280",
      "DL51EV0674",
      "DL1PD9659",
      "DL51GD3303",
      "DL51GD8905",
      "DL1PD8336",
      "DL51EV9706",
      "DL51GD2373"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL1PD4673",
      "DL1PD4449",
      "DL1PD8281",
      "DL51EV2583",
      "DL1PD8445",
      "DL1PD6168",
      "DL1PE0661",
      "DL1PD4665",
      "DL1PD8435",
      "DL1PD7923",
      "DL1PD8340",
      "DL1PD5234",
      "DL51EV2585",
      "DL1PD8320",
      "DL1PD5391"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL1PD5265",
      "DL51GD9519",
      "DL51EV4196",
      "DL51GD2211",
      "DL51GD8692",
      "DL51GD4237",
      "DL1PD9627",
      "DL51EV3742",
      "DL1PD4623",
      "DL51GD2611",
      "DL1PD9938",
      "DL1PE0152",
      "DL51GD8523",
      "DL51GD9048",
      "DL1PD8533"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL1PE0132",
      "DL1PD6693",
      "DL1PD4323",
      "DL51GD3115",
      "DL1PD5945",
      "DL1PD4245",
      "DL1PD5617",
      "DL1PD4266",
      "DL1PD8267",
      "DL1PD5660",
      "DL51EV3104",
      "DL1PD8019",
      "DL51GD8700",
      "DL51GD9021",
      "DL51GD3134"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL1PD9949",
      "DL51EV3182",
      "DL1PD9582",
      "DL1PD4333",
      "DL1PD5346",
      "DL51GD2793",
      "DL1PD7514",
      "DL51GD8498",
      "DL1PD8226",
      "DL1PD5113",
      "DL51GD2327",
      "DL51GD2914",
      "DL51GD8537",
      "DL51GD2203",
      "DL51GD2599"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL51EV2571",
      "DL1PD8009",
      "DL1PD4780",
      "DL1PD6877",
      "DL51EV9880",
      "DL51GD3188",
      "DL51GD8535",
      "DL51EV3200",
      "DL51EV9602",
      "DL51EV3280",
      "DL1PD4237",
      "DL1PD9950",
      "DL1PD7996",
      "DL51GD2337",
      "DL1PD8742"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL1PD7499",
      "DL51GD9554",
      "DL1PD5313",
      "DL51GD2944",
      "DL1PD8793",
      "DL1PE0117",
      "DL51GD3971",
      "DL51EV3781",
      "DL51EV1831",
      "DL1PD7617",
      "DL1PD9985",
      "DL51GD9068",
      "DL1PD8189",
      "DL1PD6284",
      "DL1PD5149"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL51GD2207",
      "DL1PD5930",
      "DL1PD5667",
      "DL1PD6126",
      "DL1PD5312",
      "DL1PD7578",
      "DL51EV3736",
      "DL1PD8778",
      "DL1PD6061",
      "DL1PD4859",
      "DL1PD6035",
      "DL1PD7929",
      "DL1PD7943",
      "DL1PD5284",
      "DL1PD5875"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL51EV0408",
      "DL1PD8421",
      "DL51EV4022",
      "DL1PD5728",
      "DL1PD5820",
      "DL1PD7966",
      "DL1PD4659",
      "DL1PD7498",
      "DL1PD7985",
      "DL51GD2376",
      "DL51EV3148",
      "DL1PD5133",
      "DL51GD9032",
      "DL1PD7924",
      "DL51EV0438"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL51GD2534",
      "DL51GD3186",
      "DL1PD9899",
      "DL1PD5064",
      "DL1PD5584",
      "DL1PD5763",
      "DL51GD2551",
      "DL1PD8207",
      "DL1PE0506",
      "DL1PD4987",
      "DL1PD9625",
      "DL1PD8377",
      "DL1PD8283",
      "DL51GD9093",
      "DL1PD4429"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL51GD2520",
      "DL1PD6013",
      "DL51GD2234",
      "DL1PD9665",
      "DL51GD2395",
      "DL1PD5029",
      "DL1PD8204",
      "DL1PD8460",
      "DL51GD2197",
      "DL1PD7956",
      "DL51GD8597",
      "DL1PD7396",
      "DL1PD7574",
      "DL1PD4345",
      "DL51GD2299"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL1PD5203",
      "DL51GD9060",
      "DL51EV2041",
      "DL1PD5136",
      "DL51GD8594",
      "DL51GD2737",
      "DL1PD6022",
      "DL1PD5973",
      "DL1PD7891",
      "DL51GD8698",
      "DL1PD7530",
      "DL1PD8337",
      "DL51GD2342",
      "DL1PD9141",
      "DL1PD5933"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL1PD5190",
      "DL51GD3397",
      "DL1PD8259",
      "DL1PD8589",
      "DL1PD8660",
      "DL51GD2865",
      "DL51EV9638",
      "DL51EV2892",
      "DL1PD5231",
      "DL51GD8972",
      "DL1PD7451",
      "DL51GD3390",
      "DL51EV0448",
      "DL51GD8412",
      "DL1PD8384"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL1PD4642",
      "DL51EV1865",
      "DL1PD5329",
      "DL1PD4331",
      "DL1PD8235",
      "DL1PD6855",
      "DL1PD7484",
      "DL51EV3256",
      "DL1PD4982",
      "DL1PD4973",
      "DL51EV1973",
      "DL1PD8962",
      "DL51EV1782",
      "DL1PD8334",
      "DL1PD5259"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL1PD5839",
      "DL51EV3745",
      "DL51GD9726",
      "DL1PD6444",
      "DL1PD5737",
      "DL51EV2661",
      "DL51EV3590",
      "DL1PD6140",
      "DL51EV3569",
      "DL1PD9967",
      "DL1PD8319",
      "DL1PE0692",
      "DL51GD8409",
      "DL51GD8531",
      "DL1PD8890"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL1PD8328",
      "DL1PD6004",
      "DL1PD4647",
      "DL51GD3254",
      "DL1PD8471",
      "DL1PD6010",
      "DL51EV1495",
      "DL1PD7375",
      "DL51EV3705",
      "DL1PD8269",
      "DL51EV3508",
      "DL51GD8956",
      "DL1PD8296",
      "DL51EV3737",
      "DL51EV1496"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL51GD2942",
      "DL1PD9194",
      "DL51GD2263",
      "DL1PD6166",
      "DL51GD2261",
      "DL1PD5811",
      "DL51GD2215",
      "DL51GD2613",
      "DL51EV3272",
      "DL51EV3158",
      "DL1PD7568",
      "DL51GD2123",
      "DL1PD5847",
      "DL51GD2975",
      "DL1PD7482"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL1PD5916",
      "DL51GD2689",
      "DL1PD7528",
      "DL1PD8244",
      "DL51GD2214",
      "DL1PD4976",
      "DL1PD7501",
      "DL51GD3347",
      "DL1PD8796",
      "DL1PD5906",
      "DL1PD5815",
      "DL1PD8234",
      "DL1PD4338",
      "DL1PD5885",
      "DL51GD2906"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL1PD5466",
      "DL1PD8358",
      "DL1PD5977",
      "DL1PD8932",
      "DL1PD8376",
      "DL1PD6079",
      "DL1PD8026",
      "DL1PD4541",
      "DL1PD4749",
      "DL1PD9109",
      "DL51EV3278",
      "DL1PD7974",
      "DL51EV9668",
      "DL1PD9948",
      "DL51EV0422"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL51GD9221",
      "DL1PD8438",
      "DL1PD6078",
      "DL51EV1832",
      "DL1PD5752",
      "DL1PD5005",
      "DL1PD8295",
      "DL1PD4799",
      "DL1PD5505",
      "DL51GD8413",
      "DL51EV9765",
      "DL51GD8795",
      "DL51EV1805",
      "DL51EV9752",
      "DL51EV1862"
    ]
  },
  {
    "operation_date": "2026-12-04",
    "vehicle_list": [
      "DL51EV1817",
      "DL51GD3294",
      "DL1PD6766",
      "DL51GD8908",
      "DL51EV1855",
      "DL51EV9931",
      "DL51GD3238",
      "DL51GD8922"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL1PD4960",
      "DL1PD4844",
      "DL1PD4778",
      "DL1PD4884",
      "DL1PD4856",
      "DL1PD5992",
      "DL1PD9678",
      "DL51EV0884",
      "DL1PD5761",
      "DL51GD9659",
      "DL51GD3221",
      "DL51GD9615",
      "DL1PD6060",
      "DL1PD5681",
      "DL1PD4565"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL1PD8753",
      "DL1PD5699",
      "DL1PD5984",
      "DL51EV1117",
      "DL51GD9576",
      "DL51EV1536",
      "DL1PD9699",
      "DL1PD9435",
      "DL51GD4061",
      "DL1PD5076",
      "DL51EV3155",
      "DL51GD9663",
      "DL1PD5124",
      "DL1PD5704",
      "DL51EV0491"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL51EV0816",
      "DL1PD8304",
      "DL1PD4986",
      "DL1PD4188",
      "DL1PD4769",
      "DL1PD8397",
      "DL1PD6351",
      "DL51GD2303",
      "DL51GD3400",
      "DL51GD2321",
      "DL51GD9672",
      "DL1PD8307",
      "DL51EV0895",
      "DL1PD4842",
      "DL51EV3626"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL1PD5221",
      "DL51GD9519",
      "DL1PD8417",
      "DL1PD7883",
      "DL51EV0674",
      "DL51GD2285",
      "DL1PD4851",
      "DL51GD9057",
      "DL1PD5056",
      "DL1PD9975",
      "DL1PD5892",
      "DL51GD2258",
      "DL1PD8885",
      "DL51EV3781",
      "DL1PD6016"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL1PD5621",
      "DL1PD6409",
      "DL51GD2546",
      "DL1PD6044",
      "DL51EV2586",
      "DL51EV3016",
      "DL51GD2235",
      "DL1PD4803",
      "DL51EV0897",
      "DL1PD5231",
      "DL1PD6019",
      "DL51GD3260",
      "DL1PD5705",
      "DL51GD9161",
      "DL51GD8935"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL51EV3721",
      "DL1PD5940",
      "DL51GD4210",
      "DL51GD9029",
      "DL1PD4306",
      "DL51GD9068",
      "DL1PD5145",
      "DL1PD5833",
      "DL1PD5468",
      "DL1PD8378",
      "DL1PD5025",
      "DL51EV9796",
      "DL1PD5112",
      "DL1PD8324",
      "DL1PD6015"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL1PD5907",
      "DL51GD9094",
      "DL51GD2203",
      "DL1PD5446",
      "DL51GD3466",
      "DL51EV2505",
      "DL1PD5644",
      "DL1PD5499",
      "DL1PD5514",
      "DL1PD6943",
      "DL1PD4984",
      "DL51GD9081",
      "DL1PD6062",
      "DL1PD5838",
      "DL51GD9554"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL1PD5985",
      "DL1PD5698",
      "DL51EV0830",
      "DL1PD7361",
      "DL1PD8696",
      "DL51EV9987",
      "DL1PD8319",
      "DL51EV3746",
      "DL1PD5452",
      "DL1PD6025",
      "DL1PD8255",
      "DL1PD5287",
      "DL1PD5997",
      "DL1PD4251",
      "DL1PD5098"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL51GD2277",
      "DL1PD8959",
      "DL1PD6053",
      "DL51EV0447",
      "DL1PD8455",
      "DL1PD5157",
      "DL1PD8333",
      "DL51GD2395",
      "DL1PD8241",
      "DL51GD8576",
      "DL51EV3150",
      "DL51GD9021",
      "DL1PD7811",
      "DL1PD8195",
      "DL1PD4874"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL1PD6116",
      "DL1PD8355",
      "DL1PD5938",
      "DL1PE0670",
      "DL1PD5253",
      "DL1PD8973",
      "DL1PD5943",
      "DL1PD4248",
      "DL1PD8377",
      "DL51GD3737",
      "DL1PD7997",
      "DL1PD4950",
      "DL1PD4593",
      "DL51GD9040",
      "DL1PD6428"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL51GD9075",
      "DL1PE0159",
      "DL51EV0438",
      "DL1PD8229",
      "DL1PD4926",
      "DL1PD5975",
      "DL1PD5640",
      "DL51EV3191",
      "DL1PD8369",
      "DL1PD6110",
      "DL1PD8250",
      "DL1PD6113",
      "DL1PD5573",
      "DL1PD4674",
      "DL1PD6028"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL51EV1760",
      "DL51EV3570",
      "DL51GD2694",
      "DL51EV0664",
      "DL1PD8257",
      "DL51GD2851",
      "DL1PD4760",
      "DL51EV3796",
      "DL51EV0451",
      "DL1PD5995",
      "DL1PD5614",
      "DL1PD4687",
      "DL51EV2556",
      "DL51GD8530",
      "DL1PE0121"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL1PD8197",
      "DL51EV9746",
      "DL1PD6450",
      "DL1PD8285",
      "DL1PD6046",
      "DL1PD8439",
      "DL51GD9622",
      "DL1PD5896",
      "DL51EV3762",
      "DL1PD9976",
      "DL51GD9056",
      "DL1PD8379",
      "DL1PD5183",
      "DL1PD8466",
      "DL51GD2249"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL1PD6453",
      "DL1PD4602",
      "DL1PD6442",
      "DL1PD5314",
      "DL1PD6724",
      "DL51EV0231",
      "DL1PD8343",
      "DL1PD5386",
      "DL1PD5348",
      "DL1PD5190",
      "DL51EV8680",
      "DL51EV2686",
      "DL51GD9059",
      "DL51GD8686",
      "DL1PD5238"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL51GD2289",
      "DL1PD5281",
      "DL1PD8288",
      "DL1PD4570",
      "DL1PD6877",
      "DL1PD8226",
      "DL1PD8329",
      "DL1PD5734",
      "DL1PD8828",
      "DL1PD4500",
      "DL1PD8978",
      "DL51GD9003",
      "DL1PD5236",
      "DL1PE0117",
      "DL51GD9088"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL51GD8695",
      "DL1PD4663",
      "DL1PD5088",
      "DL1PD5864",
      "DL1PD6117",
      "DL51EV3590",
      "DL51GD2910",
      "DL1PD6068",
      "DL51GD9565",
      "DL51GD2951",
      "DL1PD5767",
      "DL1PD5406",
      "DL1PD6125",
      "DL1PD5880",
      "DL1PD4672"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL1PD6157",
      "DL1PD5884",
      "DL51EV1622",
      "DL1PD6011",
      "DL1PD6128",
      "DL1PD4712",
      "DL1PD5670",
      "DL1PD5272",
      "DL1PD8231",
      "DL51GD8903",
      "DL1PD5204",
      "DL1PD4352",
      "DL1PD5757",
      "DL1PD8334",
      "DL1PD5071"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL1PD5132",
      "DL1PD4280",
      "DL51EV0203",
      "DL51GD3775",
      "DL51EV3552",
      "DL51GD9033",
      "DL1PD4603",
      "DL51GD9596",
      "DL1PD4716",
      "DL1PD8320",
      "DL1PD9544",
      "DL1PD5389",
      "DL1PD8703",
      "DL51GD9529",
      "DL1PD6030"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL1PD5933",
      "DL1PD4321",
      "DL51GD8512",
      "DL1PD8212",
      "DL1PD8404",
      "DL51EV3334",
      "DL1PD4648",
      "DL51EV3764",
      "DL51GD2238",
      "DL1PD8290",
      "DL51GD9757",
      "DL1PD8739",
      "DL1PD7622",
      "DL1PD8315",
      "DL1PD4577"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL1PD9429",
      "DL1PD8252",
      "DL1PD5932",
      "DL51GD4032",
      "DL51GD8680",
      "DL1PD8927",
      "DL1PD6446",
      "DL1PD5151",
      "DL1PD8490",
      "DL1PD5711",
      "DL51GD4042",
      "DL1PD6358",
      "DL1PD8151",
      "DL1PD5325",
      "DL1PD4855"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL1PD6034",
      "DL1PD4697",
      "DL1PD8327",
      "DL51GD8417",
      "DL1PD6726",
      "DL1PD9487",
      "DL1PD5432",
      "DL1PD4361",
      "DL1PD5888",
      "DL51EV3722",
      "DL1PD4284",
      "DL51GD2226",
      "DL1PD5450",
      "DL1PD9908",
      "DL1PD5496"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL51EV2009",
      "DL1PD9777",
      "DL51GD2389",
      "DL51EV3128",
      "DL1PD5983",
      "DL1PD4814",
      "DL1PD8522",
      "DL1PD5581",
      "DL1PD8300",
      "DL1PD4929",
      "DL1PD5174",
      "DL1PD4747",
      "DL1PD6071",
      "DL51EV0184",
      "DL1PD5471"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL1PD5415",
      "DL51GD3226",
      "DL1PD6002",
      "DL1PD4706",
      "DL1PD6378",
      "DL1PD6219",
      "DL51EV2662",
      "DL51EV0123",
      "DL1PD8296",
      "DL51GD9092",
      "DL51EV3723",
      "DL1PD4816",
      "DL1PD5349",
      "DL1PD6452",
      "DL51GD2971"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL1PD5330",
      "DL1PD6129",
      "DL1PD5247",
      "DL1PD5154",
      "DL51EV0496",
      "DL1PD4705",
      "DL51GD9089",
      "DL1PD4186",
      "DL51EV3554",
      "DL1PD9532",
      "DL51GD2631",
      "DL1PD5140",
      "DL51GD2906",
      "DL51GD9055",
      "DL1PD8567"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL1PD8534",
      "DL1PD7991",
      "DL51EV0851",
      "DL1PD8247",
      "DL1PD6050",
      "DL1PD8259",
      "DL1PD5979",
      "DL51GD9060",
      "DL1PD8244",
      "DL1PD9582",
      "DL1PD6003",
      "DL1PD8361",
      "DL1PD4989",
      "DL51GD9084",
      "DL1PD8202"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL1PD7981",
      "DL1PD5338",
      "DL1PD8233",
      "DL1PD4839",
      "DL51EV9926",
      "DL1PD5936",
      "DL51EV0154",
      "DL1PD8392",
      "DL1PD8351",
      "DL51GD8924",
      "DL51GD3390",
      "DL1PD6137",
      "DL1PD5461",
      "DL51GD2337",
      "DL1PD8342"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL51GD3254",
      "DL1PD6069",
      "DL1PD5696",
      "DL51EV2557",
      "DL1PD4847",
      "DL51GD9013",
      "DL1PD5634",
      "DL1PD8312",
      "DL51EV3034",
      "DL51GD8532",
      "DL1PD5977",
      "DL1PD6127",
      "DL1PD8332",
      "DL51EV2531",
      "DL1PD5336"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL1PD5161",
      "DL1PD4793",
      "DL51EV2591",
      "DL51EV3878",
      "DL1PD4944",
      "DL1PD6101",
      "DL1PD7056",
      "DL1PD6134",
      "DL1PD5583",
      "DL51GD4249",
      "DL51GD9014",
      "DL1PD4346",
      "DL1PD9384",
      "DL1PD5836",
      "DL1PD5942"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL51GD9007",
      "DL51GD2931",
      "DL1PD8376",
      "DL1PD5418",
      "DL1PD5649",
      "DL1PD5712",
      "DL1PD5462",
      "DL1PD6067",
      "DL51EV3555",
      "DL51GD9047",
      "DL1PD6017",
      "DL51GD9678",
      "DL1PD9815",
      "DL1PD7924",
      "DL1PD4170"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL1PD9926",
      "DL1PD8269",
      "DL1PD5428",
      "DL1PD6422",
      "DL51GD3170",
      "DL1PD5470",
      "DL51GD9096",
      "DL1PD7980",
      "DL1PD4750",
      "DL1PD8310",
      "DL1PD9523",
      "DL51EV0520",
      "DL1PD4453",
      "DL1PD9868",
      "DL51GD8993"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL1PD5242",
      "DL1PD4594",
      "DL51EV3062",
      "DL51EV3185",
      "DL1PD8283",
      "DL51GD8760",
      "DL51GD2966",
      "DL1PD8273",
      "DL1PD6107",
      "DL1PD4664",
      "DL1PD4661",
      "DL1PD6037",
      "DL1PD4676",
      "DL51GD3756",
      "DL1PD5810"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL51GD9044",
      "DL1PD5908",
      "DL1PD4591",
      "DL1PD8263",
      "DL1PD5962",
      "DL1PD4561",
      "DL1PD6377",
      "DL1PD5474",
      "DL51EV4173",
      "DL1PD5074",
      "DL1PD5445",
      "DL1PD4559",
      "DL51EV1973",
      "DL1PD6154",
      "DL1PD4330"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL51EV0212",
      "DL1PD4968",
      "DL1PD6004",
      "DL1PD5872",
      "DL1PD5431",
      "DL1PD6199",
      "DL1PD8328",
      "DL1PD8458",
      "DL51EV3245",
      "DL1PD4085",
      "DL51EV3519",
      "DL1PD4344",
      "DL51EV0408",
      "DL51GD9077",
      "DL51GD9063"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL1PD5137",
      "DL1PD4355",
      "DL51GD8942",
      "DL51GD9610",
      "DL1PD6006",
      "DL51GD9079",
      "DL1PD8413",
      "DL1PD6021",
      "DL1PD5475",
      "DL51GD9284",
      "DL51GD9726",
      "DL1PD8856",
      "DL51EV2512",
      "DL51GD8672",
      "DL1PD6038"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL51GD8948",
      "DL51GD2263",
      "DL1PD6766",
      "DL1PD8982",
      "DL1PD7923",
      "DL1PD4347",
      "DL1PD8472",
      "DL1PD7522",
      "DL51GD2310",
      "DL51EV0829",
      "DL51EV1554",
      "DL1PD8038",
      "DL51EV1557",
      "DL51GD2385",
      "DL51GD9009"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL1PD4891",
      "DL1PD5819",
      "DL1PD6135",
      "DL1PD8448",
      "DL1PD8358",
      "DL51GD8972",
      "DL1PD5894",
      "DL1PD8549",
      "DL1PD4811",
      "DL1PD7528",
      "DL51GD9002",
      "DL1PD6108",
      "DL51GD9017",
      "DL51EV3041",
      "DL1PD6816"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL51GD2257",
      "DL51GD9025",
      "DL51GD8944",
      "DL1PD4633",
      "DL51GD9074",
      "DL1PD4129",
      "DL1PD5944",
      "DL51EV3800",
      "DL1PD4197",
      "DL51GD1496",
      "DL1PD5395",
      "DL51GD2908",
      "DL1PD8198",
      "DL51GD8409",
      "DL1PD5135"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL1PD5910",
      "DL1PD4600",
      "DL1PD5178",
      "DL1PD5376",
      "DL51GD8911",
      "DL1PD7564",
      "DL1PD8434",
      "DL51EV1664",
      "DL51EV3526",
      "DL1PD7617",
      "DL1PD5488",
      "DL1PD6269",
      "DL1PD8243",
      "DL51EV9953",
      "DL1PD4742"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL51GD9696",
      "DL1PD4141",
      "DL1PD9117",
      "DL1PD8443",
      "DL51EV1897",
      "DL1PD9919",
      "DL1PD7943",
      "DL1PD8251",
      "DL1PD6089",
      "DL1PD9528",
      "DL1PD9882",
      "DL51GD2219",
      "DL51EV3195",
      "DL1PD5211",
      "DL1PD4302"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL1PD5229",
      "DL1PD6008",
      "DL51EV1729",
      "DL51GD2218",
      "DL1PD5895",
      "DL1PD6270",
      "DL51GD2642",
      "DL1PD4489",
      "DL1PD4550",
      "DL1PD5403",
      "DL51GD2276",
      "DL51GD2544",
      "DL51EV3054",
      "DL1PD5505",
      "DL51GD8615"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL51GD3238",
      "DL1PD5337",
      "DL1PD5978",
      "DL1PD6041",
      "DL1PD7595",
      "DL1PD4776",
      "DL1PD6393",
      "DL1PD5912",
      "DL1PD5959",
      "DL51EV1753",
      "DL1PD5687",
      "DL1PD5824",
      "DL1PD6042",
      "DL51GD3188",
      "DL1PD6136"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL1PD5952",
      "DL51GD3318",
      "DL1PD5110",
      "DL1PD6368",
      "DL1PD5126",
      "DL1PD6005",
      "DL1PD6043",
      "DL1PD5536",
      "DL1PD7578",
      "DL1PD6063",
      "DL1PD5042",
      "DL1PD4749",
      "DL1PD5917",
      "DL1PD8175",
      "DL51GD8479"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL1PD5911",
      "DL1PD4913",
      "DL1PD4685",
      "DL1PD4820",
      "DL1PD5426",
      "DL1PD4506",
      "DL1PD4919",
      "DL51GD2313",
      "DL51GD2016",
      "DL1PD4317",
      "DL1PD6091",
      "DL1PD5899",
      "DL1PD4948",
      "DL1PD4315",
      "DL1PD4194"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL1PD6168",
      "DL1PD5169",
      "DL1PD5638",
      "DL1PD5893",
      "DL1PD5764",
      "DL1PD6444",
      "DL1PD5960",
      "DL1PD4319",
      "DL51GD2857",
      "DL51GD3122",
      "DL1PD5430",
      "DL51GD2691",
      "DL51GD3114",
      "DL1PD8749",
      "DL1PD9886"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL1PD6465",
      "DL1PD4358",
      "DL51EV3376",
      "DL51GD2332",
      "DL1PD9403",
      "DL51EV3793",
      "DL51GD3916",
      "DL1PD8331",
      "DL51EV9769",
      "DL51GD2345",
      "DL51EV2581",
      "DL1PD8270",
      "DL1PD5906",
      "DL1PD9389",
      "DL1PD5485"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL1PD5914",
      "DL1PD4604",
      "DL1PD8287",
      "DL51GD2979",
      "DL1PD6417",
      "DL51EV1631",
      "DL51EV3156",
      "DL51GD2254",
      "DL51EV3560",
      "DL51GD2862",
      "DL51GD9031",
      "DL1PD5947",
      "DL51GD2613",
      "DL1PD5149",
      "DL1PD5667"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL1PD5058",
      "DL1PD4623",
      "DL51EV3120",
      "DL51GD2789",
      "DL51EV9706",
      "DL1PD5660",
      "DL51GD2245",
      "DL1PD4598",
      "DL1PD8227",
      "DL1PD5722",
      "DL1PD9957",
      "DL51GD2229",
      "DL1PD8751",
      "DL1PD4665",
      "DL1PD5391"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL51GD9012",
      "DL51GD8692",
      "DL1PD5804",
      "DL1PE0675",
      "DL51GD3701",
      "DL1PD8375",
      "DL1PD8281",
      "DL1PD7966",
      "DL1PD8238",
      "DL51EV4051",
      "DL51GD8919",
      "DL51GD8600",
      "DL1PD5323",
      "DL1PD4479",
      "DL1PD8956"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL51GD9093",
      "DL51EV3136",
      "DL1PE0113",
      "DL51GD8784",
      "DL1PE0132",
      "DL1PD8284",
      "DL1PD6451",
      "DL51EV9703",
      "DL51EV1758",
      "DL1PD8189",
      "DL1PD4245",
      "DL1PD9486",
      "DL51EV3182",
      "DL1PD8185",
      "DL51GD2647"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL1PD5515",
      "DL1PD6174",
      "DL1PD5129",
      "DL1PD5741",
      "DL1PD9730",
      "DL1PD8095",
      "DL1PD8497",
      "DL51GD8568",
      "DL1PD5266",
      "DL51GD3146",
      "DL1PD6160",
      "DL1PD8225",
      "DL1PD8773",
      "DL1PD7526",
      "DL1PD5192"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL1PD9920",
      "DL1PD8309",
      "DL1PD8362",
      "DL51GD2365",
      "DL1PD5639",
      "DL51GD8719",
      "DL1PD4868",
      "DL1PD8957",
      "DL1PE0171",
      "DL1PD8590",
      "DL1PD4274",
      "DL51EV1966",
      "DL1PD7547",
      "DL51GD8994",
      "DL1PD8562"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL51EV3132",
      "DL1PD7514",
      "DL51GD8516",
      "DL51EV2022",
      "DL1PD7530",
      "DL1PD4634",
      "DL1PD5313",
      "DL1PE0146",
      "DL51GD9049",
      "DL1PD6178",
      "DL51EV3144",
      "DL51GD3174",
      "DL1PD8022",
      "DL1PD7914",
      "DL51GD2230"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL1PD4102",
      "DL1PD8427",
      "DL51GD2599",
      "DL1PD8766",
      "DL1PD4800",
      "DL1PD4859",
      "DL1PD8326",
      "DL1PD8240",
      "DL1PD8217",
      "DL1PD5951",
      "DL1PE0678",
      "DL51GD8523",
      "DL51GD2969",
      "DL1PD8504",
      "DL51GD2279"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL1PD7542",
      "DL51GD8789",
      "DL1PD4780",
      "DL1PD9880",
      "DL51GD9206",
      "DL1PD4281",
      "DL1PD8357",
      "DL1PD5133",
      "DL51GD2533",
      "DL51EV2517",
      "DL1PD8150",
      "DL1PD9760",
      "DL1PD8390",
      "DL51EV3170",
      "DL51EV3319"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL51GD2507",
      "DL1PD8456",
      "DL51EV2559",
      "DL1PD4832",
      "DL51GD2689",
      "DL1PD9719",
      "DL1PD5791",
      "DL51EV0821",
      "DL1PD4554",
      "DL51GD8908",
      "DL1PD7544",
      "DL1PD9929",
      "DL1PE0501",
      "DL1PD8306",
      "DL51EV8718"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL1PD4429",
      "DL51GD8963",
      "DL1PD7935",
      "DL51GD2643",
      "DL51GD3976",
      "DL51GD2376",
      "DL51GD2259",
      "DL1PD7928",
      "DL1PD5945",
      "DL51GD8949",
      "DL1PD7958",
      "DL1PD8660",
      "DL51EV9723",
      "DL51EV3812",
      "DL1PD8184"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL1PD5366",
      "DL51GD8905",
      "DL1PD9921",
      "DL51EV3092",
      "DL1PD8314",
      "DL1PD8253",
      "DL51GD2197",
      "DL51GD3345",
      "DL1PD9574",
      "DL1PD8450",
      "DL1PD4863",
      "DL1PD4167",
      "DL51GD2793",
      "DL51GD9097",
      "DL1PD7625"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL1PD8425",
      "DL51EV3769",
      "DL1PD5806",
      "DL51GD8739",
      "DL1PD6834",
      "DL51EV0143",
      "DL1PD8838",
      "DL51EV0229",
      "DL1PD9024",
      "DL1PD4992",
      "DL1PD9576",
      "DL1PD5805",
      "DL51GD2294",
      "DL1PD5584",
      "DL51GD9062"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL51GD3182",
      "DL1PD4246",
      "DL1PD7395",
      "DL51EV3190",
      "DL51GD9032",
      "DL51GD8698",
      "DL1PD8302",
      "DL51EV2653",
      "DL51GD9042",
      "DL1PD5700",
      "DL51EV9875",
      "DL51GD8936",
      "DL1PD9918",
      "DL51GD3300",
      "DL51EV1463"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL1PD4973",
      "DL1PD8840",
      "DL1PD7556",
      "DL51EV3728",
      "DL1PD4982",
      "DL1PD5245",
      "DL1PD9554",
      "DL51GD8467",
      "DL51GD2214",
      "DL51GD3134",
      "DL1PD7574",
      "DL51EV3541",
      "DL1PD8445",
      "DL1PD5796",
      "DL1PD7994"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL1PD5735",
      "DL1PD7554",
      "DL51EV3028",
      "DL1PD8481",
      "DL1PD7491",
      "DL51GD2207",
      "DL51EV3226",
      "DL1PD4723",
      "DL1PD5913",
      "DL1PD5724",
      "DL1PD4154",
      "DL51EV3031",
      "DL51EV3171",
      "DL1PD9189",
      "DL51GD2215"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL51EV8685",
      "DL51GD2731",
      "DL1PD4867",
      "DL1PD6065",
      "DL51EV3718",
      "DL1PD8230",
      "DL1PD7533",
      "DL1PD6887",
      "DL51EV3148",
      "DL1PD8215",
      "DL1PD6123",
      "DL51GD2068",
      "DL1PD8208",
      "DL1PD8222",
      "DL1PD5781"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL51GD2134",
      "DL1PD5683",
      "DL1PD8976",
      "DL51EV1746",
      "DL51GD2569",
      "DL1PD7484",
      "DL1PD8359",
      "DL1PD5661",
      "DL51GD3115",
      "DL1PD5036",
      "DL1PD5924",
      "DL1PD7501",
      "DL1PD4525",
      "DL1PD5689",
      "DL1PD8460"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL1PD8471",
      "DL1PD5882",
      "DL1PD5783",
      "DL1PD7486",
      "DL1PD8877",
      "DL1PD5558",
      "DL1PD5941",
      "DL1PD5969",
      "DL51EV1543",
      "DL1PD5883",
      "DL1PD8418",
      "DL1PD5342",
      "DL1PD7538",
      "DL1PD6180",
      "DL1PD5988"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL1PD5752",
      "DL51GD2363",
      "DL1PD4126",
      "DL51GD2278",
      "DL1PD6164",
      "DL51EV4177",
      "DL1PD5358",
      "DL1PD5381",
      "DL51EV1805",
      "DL51GD8498",
      "DL1PD6767",
      "DL51GD8676",
      "DL51EV1817",
      "DL51EV1827",
      "DL51GD8956"
    ]
  },
  {
    "operation_date": "2026-12-05",
    "vehicle_list": [
      "DL1PD6737",
      "DL51GD8726",
      "DL51EV1825",
      "DL51GD3148",
      "DL51GD8728",
      "DL51EV9754",
      "DL51EV1840",
      "DL51GD3283",
      "DL51GD8741",
      "DL51EV9768",
      "DL1PD5028",
      "DL1PD5375"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL1PD4844",
      "DL1PD4884",
      "DL1PD4778",
      "DL51GD2303",
      "DL51GD2038",
      "DL51GD2952",
      "DL51GD9529",
      "DL1PD9626",
      "DL51GD9059",
      "DL51GD9161",
      "DL1PD5992",
      "DL51EV0447",
      "DL1PD5681",
      "DL1PD8760",
      "DL1PD4839"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL1PD5699",
      "DL1PD5984",
      "DL51GD9659",
      "DL1PD8609",
      "DL1PD6016",
      "DL51GD4061",
      "DL1PD5129",
      "DL51GD3349",
      "DL51EV3794",
      "DL1PD9909",
      "DL1PD8258",
      "DL51EV0895",
      "DL1PD8213",
      "DL1PD4851",
      "DL51GD9088"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL1PD4986",
      "DL51EV1765",
      "DL1PD4188",
      "DL51GD2235",
      "DL51GD9554",
      "DL1PD5704",
      "DL51GD2546",
      "DL51GD2285",
      "DL51GD3500",
      "DL1PD5381",
      "DL51GD2991",
      "DL1PD5221",
      "DL51EV8634",
      "DL51GD9068",
      "DL1PD6019"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL51EV8682",
      "DL1PD8344",
      "DL1PD4842",
      "DL51GD9089",
      "DL1PD8299",
      "DL1PD5892",
      "DL1PD6351",
      "DL51GD4210",
      "DL1PD5644",
      "DL51GD3295",
      "DL1PD9774",
      "DL1PD5761",
      "DL51GD8935",
      "DL1PD8378",
      "DL51GD9021"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL1PD5126",
      "DL51GD3300",
      "DL1PD5705",
      "DL51EV9752",
      "DL51EV3922",
      "DL1PD5621",
      "DL51EV3125",
      "DL1PD5468",
      "DL51EV2522",
      "DL1PD5431",
      "DL1PD7526",
      "DL1PD6943",
      "DL1PD4803",
      "DL51GD2246",
      "DL51EV0816"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL1PD8238",
      "DL51GD8919",
      "DL1PD5838",
      "DL1PD4565",
      "DL1PD5446",
      "DL51EV0897",
      "DL1PD5907",
      "DL1PD8300",
      "DL51GD9519",
      "DL51EV2505",
      "DL1PD8228",
      "DL1PD5553",
      "DL51GD2544",
      "DL1PD5499",
      "DL1PD6044"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL1PD5112",
      "DL1PD8893",
      "DL1PD5418",
      "DL51EV4022",
      "DL1PD8729",
      "DL1PD5174",
      "DL1PD7354",
      "DL1PD5833",
      "DL1PD9412",
      "DL1PD6015",
      "DL1PD4306",
      "DL51GD2363",
      "DL1PD5985",
      "DL1PD8328",
      "DL51EV2519"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL1PD5514",
      "DL51GD9081",
      "DL51EV0438",
      "DL51GD2239",
      "DL51GD9672",
      "DL51GD2297",
      "DL1PD6097",
      "DL1PD6059",
      "DL51EV0830",
      "DL1PD8362",
      "DL1PD8319",
      "DL51GD8949",
      "DL1PD5253",
      "DL51GD8576",
      "DL1PD5922"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL1PD8226",
      "DL51GD8924",
      "DL1PD6110",
      "DL1PD8734",
      "DL1PD4612",
      "DL1PD5938",
      "DL51EV3150",
      "DL51GD2906",
      "DL1PD5389",
      "DL1PD5614",
      "DL1PD8959",
      "DL1PD7811",
      "DL51EV0884",
      "DL1PD8309",
      "DL1PD4251"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL1PD6053",
      "DL51EV0203",
      "DL1PD8369",
      "DL51EV3193",
      "DL51GD9029",
      "DL1PD8333",
      "DL51GD3170",
      "DL1PD8455",
      "DL1PD8215",
      "DL51EV0451",
      "DL1PD6116",
      "DL1PD5904",
      "DL1PE0159",
      "DL51GD9031",
      "DL1PD5157"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL1PD7547",
      "DL51EV3796",
      "DL51EV0231",
      "DL1PD5340",
      "DL1PD5088",
      "DL1PD8245",
      "DL1PD6028",
      "DL1PD5356",
      "DL51EV3117",
      "DL51GD2694",
      "DL1PD6125",
      "DL51EV1773",
      "DL1PD8957",
      "DL1PD8459",
      "DL51GD8933"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL1PD5640",
      "DL51GD9097",
      "DL1PD6003",
      "DL1PD5071",
      "DL51GD8530",
      "DL1PD5067",
      "DL1PE0185",
      "DL51GD2984",
      "DL1PD4550",
      "DL51EV3770",
      "DL51GD2589",
      "DL51GD9757",
      "DL1PD6378",
      "DL1PD8466",
      "DL51GD9663"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL1PD8439",
      "DL1PD9580",
      "DL51GD9099",
      "DL1PD5695",
      "DL1PD8361",
      "DL1PD4603",
      "DL51GD8695",
      "DL51GD2249",
      "DL1PD5711",
      "DL51EV3551",
      "DL1PD5183",
      "DL1PD8563",
      "DL1PD4618",
      "DL1PD8417",
      "DL51EV3016"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL1PD5686",
      "DL1PD4685",
      "DL1PD4687",
      "DL1PD4674",
      "DL1PD6011",
      "DL1PD5406",
      "DL1PD6877",
      "DL51EV9888",
      "DL1PD8316",
      "DL1PD5894",
      "DL1PD6828",
      "DL1PD4570",
      "DL1PD6068",
      "DL1PD4663",
      "DL51GD2647"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL1PD5386",
      "DL51EV3200",
      "DL1PD9954",
      "DL1PD5896",
      "DL1PD8233",
      "DL1PD5204",
      "DL1PD5302",
      "DL51EV3878",
      "DL1PD6043",
      "DL1PD8854",
      "DL1PD8313",
      "DL51GD9565",
      "DL51EV3324",
      "DL1PD6393",
      "DL51GD9003"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL51GD2289",
      "DL1PD6117",
      "DL1PD5757",
      "DL51GD8686",
      "DL1PD9984",
      "DL51EV2565",
      "DL1PD4277",
      "DL1PD5975",
      "DL51GD3701",
      "DL51GD2910",
      "DL1PD6123",
      "DL51GD2282",
      "DL1PD6157",
      "DL1PD5197",
      "DL1PD8445"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL1PD8352",
      "DL1PD6064",
      "DL1PD8291",
      "DL1PD4648",
      "DL1PE0154",
      "DL1PD7988",
      "DL1PD5515",
      "DL1PD5276",
      "DL1PD8252",
      "DL1PD4315",
      "DL1PD5132",
      "DL51GD8903",
      "DL51GD2789",
      "DL1PD8290",
      "DL1PD4712"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL1PD8585",
      "DL1PD8209",
      "DL1PD4500",
      "DL1PD5151",
      "DL1PD7534",
      "DL51GD2527",
      "DL1PD4369",
      "DL51GD8538",
      "DL51GD3226",
      "DL1PD6126",
      "DL1PD6199",
      "DL1PD7517",
      "DL1PD6005",
      "DL1PD5496",
      "DL1PD4194"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL1PD8845",
      "DL51GD9047",
      "DL1PD5432",
      "DL51GD2277",
      "DL1PD5233",
      "DL51GD8963",
      "DL51EV3177",
      "DL1PD5858",
      "DL1PD7552",
      "DL1PD4497",
      "DL51EV0851",
      "DL1PD4697",
      "DL1PD8251",
      "DL51EV3572",
      "DL1PD5569"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL1PD9458",
      "DL1PD4361",
      "DL1PD4855",
      "DL51GD9596",
      "DL1PD5670",
      "DL1PD6034",
      "DL51EV2661",
      "DL51GD2851",
      "DL1PD8229",
      "DL51GD9017",
      "DL1PD9937",
      "DL1PD9635",
      "DL1PD4319",
      "DL1PD4984",
      "DL51EV0212"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL1PD8470",
      "DL1PD5930",
      "DL1PD5313",
      "DL1PD4321",
      "DL1PD6129",
      "DL1PD4706",
      "DL1PD4816",
      "DL51GD9012",
      "DL1PD6128",
      "DL1PD6452",
      "DL51GD9284",
      "DL1PD5712",
      "DL51EV3533",
      "DL1PD5604",
      "DL1PD8774"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL51EV0184",
      "DL1PD6042",
      "DL1PD6071",
      "DL1PD4561",
      "DL51EV3358",
      "DL1PD8427",
      "DL51EV0123",
      "DL1PD4891",
      "DL1PD5696",
      "DL1PD5415",
      "DL51GD9007",
      "DL1PD8185",
      "DL1PD5741",
      "DL51EV3524",
      "DL1PD9567"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL51GD2971",
      "DL51GD9044",
      "DL1PD6050",
      "DL1PD4231",
      "DL51EV3562",
      "DL51EV9875",
      "DL1PD8342",
      "DL1PD5140",
      "DL1PD5910",
      "DL51GD3345",
      "DL1PD5272",
      "DL51GD9622",
      "DL51GD8417",
      "DL1PD4272",
      "DL51GD2258"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL1PD8552",
      "DL1PD7934",
      "DL51GD9678",
      "DL1PD8198",
      "DL1PD8315",
      "DL1PD5154",
      "DL1PD8244",
      "DL1PD5247",
      "DL1PD8257",
      "DL1PD8355",
      "DL1PD8359",
      "DL1PD8450",
      "DL1PD6002",
      "DL1PD4602",
      "DL1PD8456"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL1PD5461",
      "DL1PD5942",
      "DL51EV1622",
      "DL1PD5336",
      "DL1PD5836",
      "DL1PD4221",
      "DL1PD8152",
      "DL1PD5338",
      "DL1PD4874",
      "DL1PD8006",
      "DL1PD6074",
      "DL51EV1710",
      "DL51GD8556",
      "DL1PD4367",
      "DL1PD4352"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL1PD5581",
      "DL1PD4639",
      "DL51GD9726",
      "DL1PD5330",
      "DL1PD4969",
      "DL51GD9040",
      "DL51GD2210",
      "DL51EV3587",
      "DL51GD9025",
      "DL51GD3238",
      "DL51GD2110",
      "DL1PD8351",
      "DL1PD5883",
      "DL51GD9610",
      "DL51GD8532"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL51GD9092",
      "DL1PD6137",
      "DL1PD8425",
      "DL1PD6127",
      "DL1PD9582",
      "DL51GD9084",
      "DL51GD2389",
      "DL1PD8297",
      "DL1PD4847",
      "DL51EV0520",
      "DL51GD3995",
      "DL1PD7361",
      "DL1PD5470",
      "DL1PD5462",
      "DL51GD9032"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL1PD8011",
      "DL1PD9934",
      "DL51GD9696",
      "DL51EV2022",
      "DL1PD4170",
      "DL1PD6101",
      "DL1PD4346",
      "DL1PD8236",
      "DL51EV2043",
      "DL51GD9057",
      "DL1PD7953",
      "DL1PD4594",
      "DL1PD8379",
      "DL1PD4989",
      "DL1PD8285"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL51EV3851",
      "DL1PD5583",
      "DL1PD5908",
      "DL1PD8288",
      "DL1PD9903",
      "DL1PD7981",
      "DL51GD9013",
      "DL1PD5118",
      "DL1PD5428",
      "DL51GD2321",
      "DL1PD5941",
      "DL1PD6067",
      "DL1PD5161",
      "DL1PD4676",
      "DL1PD5649"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL1PD9505",
      "DL51EV3188",
      "DL1PD9966",
      "DL51EV2892",
      "DL1PD4591",
      "DL1PD6063",
      "DL51GD8994",
      "DL1PD6107",
      "DL51GD2383",
      "DL1PD6037",
      "DL1PD6134",
      "DL1PD8515",
      "DL51GD8942",
      "DL51GD4016",
      "DL1PD8331"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL1PD8809",
      "DL51EV3062",
      "DL1PD5445",
      "DL51GD9055",
      "DL1PD6849",
      "DL1PD5643",
      "DL51GD9014",
      "DL1PD8234",
      "DL1PD4661",
      "DL1PD4872",
      "DL1PD6377",
      "DL1PD5437",
      "DL1PD8356",
      "DL51GD9042",
      "DL1PD5872"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL51GD9033",
      "DL51GD2583",
      "DL1PD9560",
      "DL51EV3245",
      "DL51GD2016",
      "DL51GD8948",
      "DL51EV3343",
      "DL51GD9075",
      "DL1PD7973",
      "DL1PD9535",
      "DL1PD4316",
      "DL1PD5737",
      "DL1PD8413",
      "DL1PD4638",
      "DL51GD8681"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL51EV0154",
      "DL1PD4085",
      "DL1PD5137",
      "DL1PD4256",
      "DL51EV3772",
      "DL1PD6041",
      "DL1PD4284",
      "DL1PD4749",
      "DL51GD8523",
      "DL1PD7650",
      "DL1PD4750",
      "DL1PD4463",
      "DL51GD9077",
      "DL1PD5012",
      "DL1PD5377"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL51EV0821",
      "DL1PD6108",
      "DL51GD9799",
      "DL1PD7926",
      "DL51GD9096",
      "DL1PD5991",
      "DL1PD7326",
      "DL1PD5417",
      "DL1PD5731",
      "DL51GD8747",
      "DL1PD6038",
      "DL1PD7928",
      "DL51GD8467",
      "DL51GD8993",
      "DL1PD5395"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL1PD5113",
      "DL51EV0143",
      "DL1PD7656",
      "DL51GD2205",
      "DL51EV9756",
      "DL1PD5376",
      "DL51GD2385",
      "DL1PD4633",
      "DL1PD5634",
      "DL1PD4811",
      "DL1PD4929",
      "DL51GD9009",
      "DL1PD7622",
      "DL51EV3549",
      "DL51GD1496"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL1PD9005",
      "DL51EV1733",
      "DL1PD4595",
      "DL51GD9074",
      "DL51EV3198",
      "DL51GD2908",
      "DL1PD4197",
      "DL1PD6135",
      "DL1PD5944",
      "DL1PD7538",
      "DL1PD5178",
      "DL51EV1730",
      "DL1PD4129",
      "DL1PD7998",
      "DL1PD8255"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL51GD9094",
      "DL1PD5488",
      "DL1PD5816",
      "DL1PD6269",
      "DL51EV1664",
      "DL1PD5962",
      "DL1PD8273",
      "DL51EV3737",
      "DL1PD4742",
      "DL1PD6089",
      "DL1PD5923",
      "DL1PD7545",
      "DL1PD5229",
      "DL1PD7533",
      "DL1PD8963"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL1PD9534",
      "DL51EV3596",
      "DL51GD2610",
      "DL51EV3751",
      "DL1PD4344",
      "DL51GD8719",
      "DL1PD9729",
      "DL1PD6270",
      "DL1PD4330",
      "DL1PD6465",
      "DL1PD5895",
      "DL51EV1805",
      "DL51GD8972",
      "DL51GD2230",
      "DL1PD5952"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL1PD4926",
      "DL1PD4948",
      "DL51EV9621",
      "DL1PD6219",
      "DL1PD8431",
      "DL1PD7906",
      "DL1PD5906",
      "DL1PD7484",
      "DL1PD5347",
      "DL51GD2857",
      "DL1PD4183",
      "DL1PD5085",
      "DL1PD5144",
      "DL51GD2215",
      "DL51EV1504"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL1PD6100",
      "DL1PD5912",
      "DL51GD3186",
      "DL1PD4577",
      "DL1PD4814",
      "DL1PD5915",
      "DL51GD2616",
      "DL51GD2211",
      "DL1PD7568",
      "DL1PD6417",
      "DL51EV3209",
      "DL1PD4453",
      "DL1PD5700",
      "DL1PD5536",
      "DL1PD9926"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL1PD5932",
      "DL1PD5824",
      "DL1PD4282",
      "DL51EV1603",
      "DL1PD5452",
      "DL1PD5217",
      "DL1PD5885",
      "DL1PD5966",
      "DL1PD6173",
      "DL1PD5955",
      "DL1PD5601",
      "DL1PD5325",
      "DL1PD5997",
      "DL1PD5145",
      "DL1PD5774"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL1PD4960",
      "DL1PD5458",
      "DL1PD4832",
      "DL1PD4856",
      "DL51GD2790",
      "DL51GD3122",
      "DL1PD6008",
      "DL1PE0291",
      "DL51GD3114",
      "DL1PE0129",
      "DL1PD6010",
      "DL1PD5946",
      "DL1PD4358",
      "DL51GD2234",
      "DL51GD3739"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL1PD7933",
      "DL51GD3780",
      "DL51EV2552",
      "DL51EV3741",
      "DL51EV9659",
      "DL51GD2623",
      "DL1PD4760",
      "DL1PD7502",
      "DL1PD5058",
      "DL1PD9468",
      "DL1PD5098",
      "DL1PD5346",
      "DL51EV3181",
      "DL51EV3376",
      "DL1PD4604"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL1PD5234",
      "DL1PD8212",
      "DL1PD8336",
      "DL1PD5635",
      "DL1PD8323",
      "DL1PD5149",
      "DL1PD4270",
      "DL1PD8591",
      "DL51EV3173",
      "DL1PD5575",
      "DL51EV3567",
      "DL1PD4598",
      "DL51GD2979",
      "DL51GD2243",
      "DL51EV0674"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL1PD8307",
      "DL51EV9706",
      "DL1PD5588",
      "DL51EV3176",
      "DL51EV2009",
      "DL1PD8447",
      "DL1PD6025",
      "DL1PD6027",
      "DL51GD8692",
      "DL1PD6061",
      "DL1PD4665",
      "DL51EV3554",
      "DL1PD5391",
      "DL1PD8332",
      "DL51GD2793"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL51GD9576",
      "DL51EV3170",
      "DL1PD8349",
      "DL1PD5124",
      "DL1PE0661",
      "DL1PD6234",
      "DL1PD8287",
      "DL1PD5348",
      "DL51GD3915",
      "DL51GD2862",
      "DL1PD6164",
      "DL1PD4952",
      "DL51EV3106",
      "DL1PD5648",
      "DL1PD9885"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL1PE0198",
      "DL1PD5281",
      "DL1PE0303",
      "DL51EV9800",
      "DL1PD8218",
      "DL1PE0147",
      "DL1PD8749",
      "DL1PD5176",
      "DL1PD8363",
      "DL51GD2631",
      "DL1PD9924",
      "DL51EV3940",
      "DL51GD2562",
      "DL51EV0491",
      "DL1PD8415"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL1PD9665",
      "DL51EV2686",
      "DL1PD8320",
      "DL51EV1627",
      "DL1PD8195",
      "DL51EV3161",
      "DL1PD6174",
      "DL51EV3746",
      "DL51GD8535",
      "DL51GD8756",
      "DL51GD9093",
      "DL51EV1875",
      "DL1PD5312",
      "DL51GD2327",
      "DL1PD4666"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL1PD8280",
      "DL1PD4705",
      "DL1PD7528",
      "DL1PD9880",
      "DL1PD7499",
      "DL1PD8327",
      "DL1PD4792",
      "DL1PD8897",
      "DL1PD6079",
      "DL1PD8116",
      "DL1PE0103",
      "DL51GD9062",
      "DL51GD3254",
      "DL1PD9938",
      "DL51GD2276"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL51GD2825",
      "DL51GD3115",
      "DL51GD3105",
      "DL51EV3092",
      "DL1PE0675",
      "DL51EV3175",
      "DL51GD8728",
      "DL51GD8615",
      "DL1PD4302",
      "DL1PD8013",
      "DL1PD6070",
      "DL51GD8512",
      "DL1PD7176",
      "DL51GD9060",
      "DL51GD2323"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL1PD8304",
      "DL1PD8766",
      "DL1PE0146",
      "DL1PD6178",
      "DL1PD7936",
      "DL1PD8573",
      "DL51GD2662",
      "DL51GD3924",
      "DL51EV9087",
      "DL1PD5065",
      "DL51GD9056",
      "DL1PD4793",
      "DL1PD4355",
      "DL1PD8785",
      "DL1PD4659"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL1PD7535",
      "DL1PD8590",
      "DL1PD8418",
      "DL51EV1729",
      "DL51GD2217",
      "DL51GD2757",
      "DL51EV3190",
      "DL1PD5133",
      "DL1PD8210",
      "DL1PD8661",
      "DL51GD3756",
      "DL51EV3126",
      "DL51EV3143",
      "DL51EV2525",
      "DL51EV8669"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL1PD8151",
      "DL1PD4859",
      "DL1PD9625",
      "DL1PD8250",
      "DL1PD5256",
      "DL51EV1887",
      "DL51EV3677",
      "DL1PD8366",
      "DL1PD8292",
      "DL1PD5810",
      "DL1PD6006",
      "DL1PD7570",
      "DL51GD2521",
      "DL1PD5259",
      "DL1PD7910"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL51GD8412",
      "DL1PD9525",
      "DL51GD9079",
      "DL1PD5110",
      "DL1PD7976",
      "DL51GD2969",
      "DL1PD7476",
      "DL1PD8757",
      "DL1PD5913",
      "DL1PD8324",
      "DL1PD5953",
      "DL51GD8998",
      "DL1PD4949",
      "DL1PD6717",
      "DL1PD6136"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL51EV2821",
      "DL51GD9206",
      "DL1PD4429",
      "DL51GD2576",
      "DL1PD7937",
      "DL51GD3182",
      "DL1PD5203",
      "DL1PD8207",
      "DL1PD8184",
      "DL51GD2737",
      "DL51GD9049",
      "DL1PD8267",
      "DL51GD2865",
      "DL1PD4326",
      "DL51GD3347"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL51GD9063",
      "DL1PD8375",
      "DL1PD6035",
      "DL51EV3292",
      "DL51GD8691",
      "DL51GD2261",
      "DL1PD4878",
      "DL51EV0829",
      "DL51GD2245",
      "DL51EV1439",
      "DL1PD6737",
      "DL1PD4978",
      "DL1PD4331",
      "DL1PD7542",
      "DL1PD4769"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL1PD8982",
      "DL51GD2255",
      "DL1PD5005",
      "DL1PD5343",
      "DL1PD6401",
      "DL51GD8955",
      "DL1PD5735",
      "DL1PD8987",
      "DL51GD2942",
      "DL1PD7465",
      "DL1PD7486",
      "DL51GD2975",
      "DL51GD3318",
      "DL1PD5697",
      "DL1PD6144"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL51EV3195",
      "DL1PD6021",
      "DL51GD8415",
      "DL1PD5135",
      "DL51EV3519",
      "DL1PD4208",
      "DL51EV2041",
      "DL1PD5342",
      "DL1PD6168",
      "DL1PD7564",
      "DL1PD5273",
      "DL51EV3055",
      "DL1PD5811",
      "DL1PD8182",
      "DL1PD9981"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL1PD4092",
      "DL1PD7530",
      "DL1PD9920",
      "DL1PD5171",
      "DL1PD5025",
      "DL1PD9093",
      "DL1PD4126",
      "DL51GD2345",
      "DL51EV3215",
      "DL1PD7544",
      "DL1PD5820",
      "DL1PD4332",
      "DL51EV1678",
      "DL1PD5853",
      "DL1PD8253"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL1PD7487",
      "DL51GD2547",
      "DL1PD5373",
      "DL1PD5880",
      "DL1PD5687",
      "DL51GD2691",
      "DL51EV3158",
      "DL1PD6409",
      "DL1PD8202",
      "DL51GD2920",
      "DL1PD8271",
      "DL51GD3106",
      "DL51GD2279",
      "DL1PD5948",
      "DL51GD2197"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL1PD8012",
      "DL1PD8793",
      "DL51EV8675",
      "DL1PD5661",
      "DL1PD8381",
      "DL1PD5263",
      "DL1PD9892",
      "DL51GD8739",
      "DL1PD5960",
      "DL1PD5596",
      "DL1PD5220",
      "DL1PD5949",
      "DL1PD4718",
      "DL1PD5900",
      "DL1PD6422"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL51GD2310",
      "DL1PD5091",
      "DL1PD5014",
      "DL1PD5729",
      "DL51EV3538",
      "DL51EV2596",
      "DL51EV4118",
      "DL51EV3742",
      "DL1PD8440",
      "DL1PD6091",
      "DL51GD8760",
      "DL51EV2507",
      "DL1PD5120",
      "DL51EV1832",
      "DL51EV9768"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL51EV1825",
      "DL1PD5891",
      "DL51EV1853",
      "DL51EV9783",
      "DL51GD8680",
      "DL1PD5042",
      "DL1PD5152",
      "DL51EV1858",
      "DL51GD3220",
      "DL51EV9738",
      "DL51GD8516",
      "DL51GD8979",
      "DL51EV1855",
      "DL51GD8700",
      "DL51GD3283"
    ]
  },
  {
    "operation_date": "2026-12-06",
    "vehicle_list": [
      "DL1PD5189",
      "DL1PD6746"
    ]
  }
]

FAILED_LIST = [{
    "operation_date": "2026-11-17",
    "vehicle_list": [
      "DL1PD4960",
      "DL1PD4844",
      "DL1PD4884",
      "DL1PD5536",
      "DL1PD4832",
      "DL51GD9659",
      "DL1PD5727",
      "DL51GD9576",
      "DL1PD9575",
      "DL51GD9099",
      "DL1PD5505",
      "DL1PD5992",
      "DL1PD5699",
      "DL1PD5761",
      "DL51GD3720"
    ]
  }]


def log(*args):
    print(datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "|", *args, flush=True)


def check_cron_status():
    """Return True only when the API says success and no cron is running."""
    try:
        response = requests.get(f"{BASE_URL}/status", headers=HEADERS, timeout=REQUEST_TIMEOUT)
        log("Status API Response Code", response.status_code)
        res = response.json()
        return res.get('success') == True and (res.get('data') or {}).get('running') is None
    except Exception as e:
        log("Status API error:", e)
        return False


def wait_until_cron_free():
    """Hit the status API every POLL_INTERVAL seconds until it returns True."""
    while True:
        if check_cron_status():
            log("Cron is free")
            return
        log(f"Cron still running, rechecking in {POLL_INTERVAL} sec")
        time.sleep(POLL_INTERVAL)


def process_cron(vehicle):
    """Start the cron for one batch. Returns True if the API accepted it."""
    payload = json.dumps({
        "date": vehicle["operation_date"],
        "vehicles": vehicle["vehicle_list"],
        "dryRun": False
    })
    log(payload)
    try:
        response = requests.post(f"{BASE_URL}/run-vehicles", headers=HEADERS, data=payload, timeout=REQUEST_TIMEOUT)
        log("Run API Response Code", response.status_code)
        log("Run API Response", response.text)
        return response.json().get('success') == True
    except Exception as e:
        log("Run API error:", e)
        return False


def save_failed(failed):
    with open(FAILED_FILE, "w") as f:
        json.dump(failed, f, indent=2)


def run(batches = VEHICLE_LIST):
    failed = []
    total = len(batches)
    for i in range(START_INDEX, total):
        vehicle = batches[i]
        # Never start a batch while a cron is still running
        wait_until_cron_free()

        log(f"Batch {i + 1}/{total} | date {vehicle['operation_date']} | vehicles {vehicle['vehicle_list']}")
        if process_cron(vehicle):
            # Give the server a moment to register the job before the next status check
            time.sleep(POLL_INTERVAL)
        else:
            log(f"Batch {i + 1} FAILED, saved to {FAILED_FILE}")
            failed.append(vehicle)
            save_failed(failed)

    wait_until_cron_free()
    log(f"All done. {total - START_INDEX - len(failed)} succeeded, {len(failed)} failed.")


# if __name__ == "__main__":
#     run(VEHICLE_LIST)      # to retry failures, use run(FAILED_LIST)