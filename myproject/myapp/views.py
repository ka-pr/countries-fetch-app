import requests
from django.http import JsonResponse
from django.shortcuts import render
from dateutil import parser, relativedelta, rrule
from datetime import datetime
from dateutil.rrule import MO, TU, WE, TH, FR, SA, SU

def home(request):
    return render(request, 'index.html')


def fetch_from_api(request):
    url = "https://restcountries.com/v3.1/all"

    try:
        resp = requests.get(url, {"fields": "name,capital,region,population,flags"}, timeout=10)

        if not resp.ok:
            return JsonResponse({
                "success": False,
                "status_code": resp.status_code,
                "error": resp.reason
            }, status=resp.status_code)

        data = resp.json()
        return JsonResponse({
            "success": True,
            "data": data
        }, safe=False)

    except requests.exceptions.RequestException as e:
        return JsonResponse({"error": f"Request failed: {str(e)}"}, status=500)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)


def date_test(request):
    now = datetime.now()

    examples = {
        "current_datetime": now.strftime("%Y-%m-%d %H:%M:%S"),
        "today": now.date().isoformat(),

        # Fixed dates (parser works great here)
        "parsed_fixed_dates": {
            "christmas_2025": parser.parse("2025-12-25").strftime("%Y-%m-%d"),
            "new_year_2026": parser.parse("January 1, 2026").strftime("%Y-%m-%d"),
        },

        # Relative dates with relativedelta
        "relative_dates": {
            "one_month_later": (now + relativedelta.relativedelta(months=+1)).strftime("%Y-%m-%d"),
            "three_months_ago": (now + relativedelta.relativedelta(months=-3)).strftime("%Y-%m-%d"),
            "next_year": (now + relativedelta.relativedelta(years=+1)).strftime("%Y-%m-%d"),
            "in_two_weeks": (now + relativedelta.relativedelta(weeks=+2)).strftime("%Y-%m-%d"),
        },

        # Next / Last weekdays — using proper constants (no type error)
        "next_weekdays": {
            "next_monday": list(rrule.rrule(rrule.WEEKLY, count=1, byweekday=MO, dtstart=now))[0].strftime("%Y-%m-%d"),
            "next_friday": list(rrule.rrule(rrule.WEEKLY, count=1, byweekday=FR, dtstart=now))[0].strftime("%Y-%m-%d"),
            "next_sunday": list(rrule.rrule(rrule.WEEKLY, count=1, byweekday=SU, dtstart=now))[0].strftime("%Y-%m-%d"),
            "last_friday": list(rrule.rrule(rrule.WEEKLY, count=1, byweekday=FR, dtstart=now - relativedelta.relativedelta(days=7)))[0].strftime("%Y-%m-%d"),
        },

        "days_until_new_year": str(relativedelta.relativedelta(datetime(now.year + 1, 1, 1), now)),
    }

    return JsonResponse({
        "success": True,
        "message": "python-dateutil examples (type-safe version)",
        "data": examples
    })