select *
from trips t
join cargo c
on t.idtrips=c.trip
where idtrips = $id;