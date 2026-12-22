def solution (hauteurs) :
    if len(hauteurs) < 3 : return 0

    total = indice =  0
    while indice + 1 < len (hauteurs) :
        plus_grand = None
        for i in range (indice+1 , len(hauteurs)) :
            if hauteurs[indice] <= hauteurs[i] :
                plus_grand = i
                break

        if plus_grand is not None : 
            for i in range(indice, plus_grand ) :
                total += hauteurs[indice] - hauteurs[i]
                indice = plus_grand

        else : hauteurs , indice = hauteurs[indice:][::-1] , 0

    return total

        

