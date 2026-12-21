from datetime import datetime


def get_days_from_today(date):
    # считаем скок дней прошло от даты до сегодня
    try:
        given_date = datetime.strptime(date, "%Y-%m-%d").date()
    except (ValueError, TypeError):
        # кривая дата не падаем
        print("Неправильний формат дати, треба РРРР-ММ-ДД")
        return None

    today = datetime.today().date()
    return (today - given_date).days


if __name__ == "__main__":
    print(get_days_from_today("2021-10-09"))
    print(get_days_from_today("хрень"))
