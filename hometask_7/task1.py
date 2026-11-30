from datetime import datetime

def news_map(rowdata: str):
    data = rowdata.split(",", 1)

    try:
        result = datetime.strptime(data[1].strip(), "%B %d, %Y").date()
    except ValueError:
        try:
            result = datetime.strptime(data[1].strip(), "%d.%m.%y").date()
        except ValueError:
            result = datetime.strptime(data[1].strip(), "%d %B %Y").date()
    return result



input_data = [
    "The Moscow Times — Wednesday, October 2, 2002",
    "The Guardian — Friday, 11.10.13",
    "Daily News — Thursday, 18 August 1977",
]

for newspaper in input_data:
    print(news_map(newspaper))