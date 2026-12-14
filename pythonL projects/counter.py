import time
timr=int(input("Enter time of secs to set timer : "))
for x in range (timr,0,-1):
    seconds=x%60
    min=int(x/60)%60
    hours=int(x/3600)%24
    time.sleep(1)
    print(f"{hours:02}:{min:02}:{seconds:02}")
print("Timeup")