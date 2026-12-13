
def dot_product (vector1:list[float] , vector2:list[float]) -> float:
    if len(vector1) != len(vector2) :
        raise ValueError("Vectors must have the same length")
    return sum(x * y for x, y in zip(vector1, vector2))
