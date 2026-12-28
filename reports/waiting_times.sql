select
    repo,
    avg(hours) as average_hours,
    max(hours) as worst
from waiting_times
where day > current_date - 30
group by repo
order by average_hours desc;

select
    repo,
    day,
    hours
from waiting_times
where repo = 'octo/demo';
