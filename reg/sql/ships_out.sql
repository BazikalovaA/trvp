select id_ship, name
from ship s left join regs r using(id_ship)
where (r.out_date is not null)or(r.id_regs is null);