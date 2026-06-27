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

@app.get('/today', summary='Get current date')
def get_current_month_dates():
    today = get_dict_year_month_day_from_datetime_date(datetime.today().date())
    return today

@app.get('/month_{step}_days', summary='Get chosen month dates array')
def get_current_month_dates(step: int):
    dates = []
    today = get_dict_year_month_day_from_datetime_date(datetime.today().date())
    curr_year = today["year"]
    curr_month = today["month"]
    chosen_year = curr_year + (curr_month + step) // 12
    chosen_month = (curr_month + step % 12 ) % 12 
    if chosen_month == 0: chosen_month = 12
    month_date_iter = c.itermonthdates(chosen_year, chosen_month)
    for day in month_date_iter:
        dates.append(get_dict_year_month_day_from_datetime_date(day))
    return dates

if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)
