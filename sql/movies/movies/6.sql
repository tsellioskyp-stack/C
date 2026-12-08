-- 6. Average rating of movies in 2012
SELECT AVG(rating) FROM ratings JOIN (SELECT id FROM movies WHERE year = '2012') AS k ON ratings.movie_id = k.id;