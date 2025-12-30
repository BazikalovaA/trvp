select *
from regs as r join ship as s using(id_ship) join prichal using(id_prichal)
where out_date IS NULL;