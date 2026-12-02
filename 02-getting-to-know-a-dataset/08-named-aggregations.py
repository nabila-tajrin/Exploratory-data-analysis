continent_summary = unemployment.groupby("continent").agg(
    mean_rate_2021 = ('2021','mean'),
    std_rate_2021 = ('2021','std'),
)
print(continent_summary)
