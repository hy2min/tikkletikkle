import requests
from bs4 import BeautifulSoup
from django.http import JsonResponse

def candle(request):
    code = request.GET.get("code", "005930")
    page = request.GET.get("page", "1")
    is_index = code in ["KOSPI", "KOSDAQ"]

    if is_index:
        url = f"https://finance.naver.com/sise/sise_index_day.nhn?code={code}&page={page}"
        selector = "table.type_1 tr"
    else:
        url = f"https://finance.naver.com/item/sise_day.nhn?code={code}&page={page}"
        selector = "table.type2 tr"

    headers = {
        "User-Agent": "Mozilla/5.0",
    }
    res = requests.get(url, headers=headers)
    soup = BeautifulSoup(res.text, "html.parser")
    rows = soup.select(selector)

    result = []
    for row in rows:
        tds = row.select("td")
        if len(tds) < 2:
            continue
        date = tds[0].text.strip()
        price = tds[1].text.strip().replace(",", "")
        if price.isdigit():
            result.append({"date": date, "close": int(price)})
    return JsonResponse(result, safe=False)

def companies(request):
    url = 'https://finance.naver.com/sise/sise_market_sum.naver?&page=1'
    headers = {
        "User-Agent": "Mozilla/5.0",
    }

    res = requests.get(url, headers=headers)
    soup = BeautifulSoup(res.text, 'html.parser')
    rows = soup.select('table.type_2 tr')

    companies = [
        {"name": "KOSPI", "code": "KOSPI"},
        {"name": "KOSDAQ", "code": "KOSDAQ"},
    ]

    for row in rows:
        a_tag = row.select_one('a.tltle')
        if a_tag:
            name = a_tag.text.strip()
            code = a_tag['href'].split('=')[-1]
            companies.append({"name": name, "code": code})

    return JsonResponse(companies, safe=False)
