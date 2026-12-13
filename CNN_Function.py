from dot_product import dot_product

def CNN ( main : list[float] , kernel:list[float] ) -> list[float] :
    result = [] ;
    for i in range(len(main)):
        temp = main[i:i + len(kernel)]
        dot_result = dot_product(temp,kernel) ;
        result.append(dot_result)

    return result
