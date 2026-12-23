import csv


def read_rows(f):
    return list(csv.DictReader(f))
