import math
import matplotlib.pyplot as plt
from tabulate import tabulate
class Rational:
    def __init__(self,x=0,y=1):
        if y==0:
            raise ValueError("Denominator cannot be zero")
        if y<0:
            x=-x
            y=-y
        self.num=x
        self.den=y
        self.simplify()
    def simplify(self):
        d=math.gcd(abs(self.num),abs(self.den))
        self.num//=d
        self.den//=d
    def __add__(self,other):
        if isinstance(other,int):
            other=Rational(other)
        return Rational(self.num*other.den+self.den*other.num,self.den*other.den)
    def __str__(self):
        if self.den==1:
            return str(self.num)
        return f"{self.num}/{self.den}"
    def to_float(self):
        return self.num/self.den
class Vector2D:
    def __init__(self,x,y):
        if not isinstance(x,Rational):
            x=Rational(x)
        if not isinstance(y,Rational):
            y=Rational(y)
        self.x=x
        self.y=y
    def __add__(self,other):
        return Vector2D(self.x+other.x,self.y+other.y)
    def __str__(self):
        return f"({self.x}, {self.y})"
def pvt(vec):
    vec=vec.replace(" ","").replace("(","").replace(")","")
    parts=vec.split(",")
    if len(parts)!=2:
        raise ValueError("Enter two coordinates")
    coords=[]
    for x in parts:
        if "/" in x:
            n,d=x.split("/")
            coords.append(Rational(int(n),int(d)))
        else:
            coords.append(Rational(int(x)))
    return Vector2D(coords[0],coords[1])
def plot_vectors(v1,v2,result):
    x1=v1.x.to_float()
    y1=v1.y.to_float()
    x2=v2.x.to_float()
    y2=v2.y.to_float()
    xr=result.x.to_float()
    yr=result.y.to_float()
    plt.quiver(0,0,x1,y1,angles="xy",scale_units="xy",scale=1,color='blue')
    plt.quiver(0,0,x2,y2,angles="xy",scale_units="xy",scale=1,color='green')
    plt.quiver(0,0,xr,yr,angles='xy',scale_units='xy',scale=1,color='red')
    limit=max(abs(x1),abs(y1),abs(x2),abs(y2),abs(xr),abs(yr))+1
    plt.xlim(-limit,limit)
    plt.ylim(-limit,limit)
    plt.grid()
    plt.axhline(0)
    plt.axvline(0)
    plt.show()
def calc(v1,v2):
    return v1+v2
def ft(v1,v2,result):
    table_data=[[f"Vector 1: {v1}","Blue"],[f"Vector 2: {v2}","Green"],[f"Sum: {result}","Red"]]
    headers=["VECTOR","COLOR"]
    return tabulate(table_data,headers=headers,tablefmt="grid")
def main():
    try:
        v1=pvt(input("Enter first vector: "))
        v2=pvt(input("Enter second vector: "))
        result=calc(v1,v2)
        print("Sum:",result)
        print(ft(v1,v2,result))
        plot_vectors(v1,v2,result)
    except ValueError as e:
        print("Error:",e)
if __name__=="__main__":
    main()