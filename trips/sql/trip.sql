select t.idtrips as trip, b.name as boat, d.name as dest
from trips t
left join destinations d
on t.dest=d.iddestinations
left join boat b
on t.boat=b.idboat;