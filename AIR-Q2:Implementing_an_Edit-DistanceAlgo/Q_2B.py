def phrase_distance(phrase1, phrase2):

    #Split phrase into lists of words 
    words1 = phrase1.split()
    words2 = phrase2.split()


    m = len(words1)
    n = len(words2)

    #dp[i][j] represents the distance between the first i word of the phrase1 and the firstj word of phrase2 
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    #Base case: deleting words
    for i in range(m +1):
        dp[i][0] = i
    
    #Base case: inserting words
    for j in range(n + 1): 
        dp[0][j] = j

    #fill the dp table 
    for i in range(1, m + 1):
        for j in range(1,n + 1): 


            # If the current words are the same, 
            #edit option is not needed 
            if words1[i - 1] == words2[j -1]:
                dp[i][j] = dp[i -1][j - 1]
            
            
            else: 
                # Chooses the minimum cost operation: 
                #deletes, insert, or substitute a word

                dp[i][j] = min( 
                    dp[i - 1][j],       #delete a word 
                    dp[i][j - 1],       #insert a word 
                    dp[i - 1][j -1]     #substitute a word 
                ) + 1


    return dp[m][n]





print(phrase_distance(
    "two dogs and two cats",
    "two cats and two dogs"
))

print(phrase_distance(
    "two dogs and two cats",
    "three dogs and two cats"
))



