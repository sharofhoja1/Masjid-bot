import requests

def get_namoz_times(city="Tashkent", country="Uzbekistan"):
    url = "https://api.aladhan.com/v1/timingsByCity"
    params = {
        "city": city,
        "country": country,
        "method": 2
    }

    response = requests.get(url, params=params)
    data = response.json()
    timings = data["data"]["timings"]

    return (
        f"🌙 *Bugungi namoz vaqtlari* ({city})\n\n"
        f"Bomdod: {timings['Fajr']}\n"
        f"Peshin: {timings['Dhuhr']}\n"
        f"Asr: {timings['Asr']}\n"
        f"Shom: {timings['Maghrib']}\n"
        f"Xufton: {timings['Isha']}"
    )
