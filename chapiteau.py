

def solution(terrain) :
    if not terrain or not terrain[0] : return 0 
    plus_grand_carre = [[0 for colonnes in ligne ] for ligne in terrain]
    meilleur = 0

    for i , ligne in enumerate(terrain) :
        for j , case in enumerate(ligne) :
            if case == 0 : 
                if i ==0 or j == 0 : plus_grand_carre[i][j] = 1
                else : plus_grand_carre[i][j] = 1 + min(plus_grand_carre[i-1][j], plus_grand_carre[i][j-1] ,plus_grand_carre[i-1][j-1])


    return max (max(lignes) for lignes in plus_grand_carre) **2



print(solution([
                [0,0,1,0,0,0],
                [0,0,0,0,0,1],
                [1,0,0,0,0,0],
                [0,1,0,0,0,0],
]))
