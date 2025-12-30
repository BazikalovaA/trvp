select distinct(e.id_s) as id_s, e.name as name, e.job as job
from employees e left join teams t on e.id_s=t.id_s
where ((t.id_teams is null)or(t.finish_date<CURDATE()))and(e.finish_date is null)and(
(select count(*)
from teams
where finish_date>=CURDATE() and id_s=t.id_s
)=0);