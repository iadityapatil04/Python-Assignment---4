lst = [10,20,30]
tpl = (10,20,30)

lst[0] = 100
tpl[0] = 100    #Line 5 gets TypeError because tuples are immutable and can not be modified