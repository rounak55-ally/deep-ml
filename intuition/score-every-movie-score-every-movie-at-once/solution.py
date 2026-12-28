def scores(movies, taste):
    # movies: the catalogue (a numpy array), one row per movie: how much of each genre it has
    # taste: how much you like each genre (a numpy array), the same genres in the same order
    # return how much you'll enjoy each movie: one score per movie
    movie_rating = [0 for i in range(len(movies))]

    if(len(movies[0]) != len(taste)):
        return -1 

    for i in range(len(movies)):
        score = 0
        for j in range((len(taste))):
            score += (movies[i][j] * taste[j])

        movie_rating[i] = score
    
    return movie_rating

    pass
