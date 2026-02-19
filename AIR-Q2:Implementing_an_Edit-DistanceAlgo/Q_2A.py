def edit_distance(word1, word2):
#the lengths of each word
    m = len(word1)
    n = len(word2)

    #dp i,j account for the edit distance between 
    #the first i character of the word1 and the first j characters of word2
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    #Base case: Converting a word to an empty string requires deletions
    for i in range(m + 1):
        dp[i][0] = i

    #Base case: Converting an empty string to a word requires insertions
    for j in range(n + 1): 
        dp[0][j] = j 

    #Build the DP table bottom-up
    for i in range(1, m + 1):
        for j in range(1, n + 1):

            # If vharacters match, no new edit is required 
            if word1[i - 1] == word2[j - 1]:
                dp[i][j] = dp[i -1][j-1]

            else: 

                dp[i][j] = min(
                    dp[i - 1][j],       #delete a character 
                    dp[i][j -1],        #insert a character 
                    dp[i - 1][j -1]     #substitute a character
                ) +1

    #Final cell contains the edit distance
    return dp[m][n]



print(edit_distance("potting", "putting"))         #Outpu: 1
print(edit_distance("banana", "bananas"))          #Output: 1

    

