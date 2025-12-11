from datetime import datetime  
from datetime import timedelta  
from datetime import date    
Begindatestring = date.today()   
print("Beginning date")  
print(Begindatestring)    
Enddate = Begindatestring + timedelta(days=10)
print("Ending date")  
print(Enddate)