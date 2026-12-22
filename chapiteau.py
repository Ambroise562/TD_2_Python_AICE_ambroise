# def solution(terrain) :
#     if not terrain or not terrain[0] : return 0 

#     def possible(matrice, l , c) :

#         cote , cmp = 1 , 1
#         while l+cmp < len(matrice) and c+cmp < len(matrice[0]) :
#             if matrice[l][c+cmp] == matrice[l+cmp][c] == 0 : cote += 1
#             else : break
#             cmp += 1

#         def carre_sans_obstacle(matrice, l , c , cote) :
#             if cote == 1 : return 1

#             trouve = False
#             for i in range (l , l+cote) :
#                 for j in range (c, c+cote) :
#                     if matrice [i][j] == 1 : 
#                         trouve = True
#                         break
#                 if trouve : break

#             if not trouve : return cote
#             else : 
#                 cote = max (i-l , j-c )
#                 return carre_sans_obstacle(matrice , l , c , cote-1)

#         return carre_sans_obstacle(matrice , l , c , cote)


#     possibilite = []
#     for i, ligne in enumerate(terrain) :
#         for j , case in enumerate(ligne) :
#             if case == 0 : possibilite.append(possible(terrain, i ,j ))

#     return max(possibilite)**2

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
