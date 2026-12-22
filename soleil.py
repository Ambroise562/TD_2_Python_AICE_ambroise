def solution(batiment) :
    if not batiment or not batiment[0] : return []

    lignes , colonnes = len(batiment) , len(batiment[0])
    batiment_eclaire = [[1 if hauteur > 0 else 0  for hauteur in l ] for l in batiment]

    for i , ligne in enumerate(batiment) :
        for j , hauteur in enumerate(ligne) :
            if batiment_eclaire [i][j] == 1 : 
                for k in range(1,hauteur) :
                    if (j+k) < len(ligne) :
                        if ligne[j+k] + k < batiment[i][j] : batiment_eclaire [i][j+k] = 0
    return batiment_eclaire

        
print (solution([[4,1,1,2],[0,3,1,1], [2,2,0,1]]))
