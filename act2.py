import time
import random
def generate_random_date(start_date,end_date):
    random_time=random.random()
    start_time=time.mktime(time.strptime(start_date,"%Y-%m-%d"))
    end_time=time.mktime(time.strptime(end_date,"%Y-%m-%d"))
    random_time=start_time+(end_time-start_time)*random_time
    return time.strftime("%Y-%m-%d",time.localtime(random_time))
start_date=input("enter the starting date(YYYY-MM-DD)")
end_date=input("enter the END date(YYYY-MM-DD)")
result=generate_random_date(start_date,end_date)
print ("the random date is generated  as ",result)

    

