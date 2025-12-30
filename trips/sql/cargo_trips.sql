select idtrips as trip
from trips
where dest=(select dest
            from trips
            where idtrips=$trip);