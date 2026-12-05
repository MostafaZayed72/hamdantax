import csv
import json

with open(r'f:\projects\hamdantax\filtered_restaurants_south_florida.csv', mode='r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    first_10 = [next(reader) for _ in range(10)]

for r in first_10:
    print(r['Business Name'], '---', r['Location City'], '---', r['Primary Phone Number'])
