def complement(strand: str) -> str:
    return strand.translate(str.maketrans("ATCG", "TAGC"))
