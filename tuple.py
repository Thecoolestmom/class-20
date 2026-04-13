e=("hells coming with me",12,45,9.0,4.5)
print(e)
print(type(e))
print(len(e))
f=("nothing BUT FILTH!","WHY DONT YOU GO AHEAD AND DIE ALRADY LIKE THE OTHERS",12,60,9.9,3.3)
print(f)
g=e+f
print(g)
h=g+("next time TRY THREE LIVES!",2,"time",12,34,56,7.8)
print(h)
print(h.count(12))
slice1=h[4:9]
print(slice1)
print(h[:7])
print(h[9:])


#activity 2
def palindef(r):
    e=len(r)-1
    s=0
    while s<e:
        if r[s]!=r[e]:
            return False
        s+=1 
        e-=1
    return True
r=(1,2,3,3,2,1)
if palindef(r):
    print("the tuple is a palindrome")
else:
    print("the tuple is not a palindrome")


#activity 3
p=(0,0,0,0,0,1,1,0,1,1)
sunny=0
rainy=0
for i in range(0,10):
    if p[i]==0:
        rainy+=1
    else:
        sunny+=1
if sunny>rainy:
    print("bad weather sunny day")
else:
    print("gud weather rainy day")