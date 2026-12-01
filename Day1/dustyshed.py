import heapq

count_dict = {}
f=open(".\\Day1\\input.txt","r")
for val in f:
    num = int(val)
    if num not in count_dict:
        count_dict[num]=1
    else:
        count_dict[num]+=1
    #end if
#next val
f.close()
a,b,c=heapq.nlargest(3, count_dict, key=count_dict.get)
print("Most Common:",a*b*c)
a,b,c=heapq.nsmallest(3, count_dict, key=count_dict.get)
print("Least Common:",a*b*c)


