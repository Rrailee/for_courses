import pandas as pd

def production_year(title):
    years = list(range(1950,2011))
    for year in years:
        if f'({year})' in title:
            return year
    return 1900
    

df = pd.read_csv('movies_stats.csv')

df['years'] = df['title'].apply(production_year)

print(df.groupby('years')['rating'].agg(['mean']).round(2).sort_values('mean',ascending=True))


