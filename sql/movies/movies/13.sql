-- 13. Names of all people who starred in a movie in which Kevin Bacon also starred
-- Firstly, lets get the table of movie_ids where Kevin Bacon starred
-- SELECT movie_id FROM movies JOIN stars ON stars.movie_id = movies.id JOIN people ON stars.person_id = people.id WHERE name = 'Kevin Bacon';
SELECT name FROM people JOIN stars ON people.id = stars.person_id WHERE stars.movie_id IN (SELECT movie_id FROM movies JOIN stars ON stars.movie_id = movies.id JOIN people ON stars.person_id = people.id WHERE name = 'Kevin Bacon');