select
dept_name ,
(select count(student_id) from student where dept_id=dep.dept_id) as student_number
from department dep
order by student_number desc , 1 asc;