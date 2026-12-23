import csv


def read_csv_streaming(file):
    reader = csv.DictReader(file)
    for row in reader:
        yield row
