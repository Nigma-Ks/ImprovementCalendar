from fastapi import FastAPI
import calendar
import datetime
import uvicorn
from datetime import datetime, date, time

app = FastAPI()
c = calendar.LocaleHTMLCalendar(locale='Russian_Russia')

def get_dict_year_month_day_from_datetime_date(date):
    [year, month, day] = date.timetuple()[:3]
    return {
        "year": year,
        "month": month,
        "day": day
    }

@app.get('/', summary='Get current month dates and current date as fst arg in array')
def get_current_month_dates():
    dates = []
    dates.append(get_dict_year_month_day_from_datetime_date(datetime.today().date()))
    month_date_it = c.itermonthdates(dates[0]["year"], dates[0]["month"])
    for day in month_date_it:
        dates.append(get_dict_year_month_day_from_datetime_date(day))
    return dates

if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)