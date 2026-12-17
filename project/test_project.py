import pytest
from project import Rational,Vector2D,pvt,calc,ft
def test_rs():
    r=Rational(2,4)
    assert r.num==1
    assert r.den==2
    r=Rational(6,3)
    assert str(r)=="2"
def test_rn():
    r=Rational(3,-6)
    assert r.num==-1
    assert r.den==2
    assert str(r)=="-1/2"
def test_rz():
    with pytest.raises(ValueError):
        Rational(1,0)
def test_rp():
    assert str(Rational(1,2)+Rational(1,3))=="5/6"
    assert str(Rational(1,2)+Rational(1,2))=="1"
    assert str(Rational(1,2)+1)=="3/2"
    assert str(Rational(-1,3)+Rational(1,3))=="0"
def test_rf():
    assert Rational(1,4).to_float()==0.25
    assert Rational(-3,2).to_float()==-1.5
def test_ca():
    a=Vector2D(1,5)
    b=Vector2D(2,0)
    assert str(calc(a,b))=="(3, 5)"
def test_vp():
    v=Vector2D(1,2)+Vector2D(3,4)
    assert str(v)=="(4, 6)"
    v=Vector2D(Rational(1,2),Rational(1,3))+Vector2D(Rational(1,2),Rational(2,3))
    assert str(v)=="(1, 1)"
def test_pvt():
    assert str(pvt("(1, 2)"))=="(1, 2)"
    assert str(pvt("3,-4"))=="(3, -4)"
    assert str(pvt("(1/2, 3/4)"))=="(1/2, 3/4)"
    assert str(pvt("2/4, 5"))=="(1/2, 5)"
def test_pvte():
    with pytest.raises(ValueError):
        pvt("1")
    with pytest.raises(ValueError):
        pvt("1,2,3")
    with pytest.raises(ValueError):
        pvt("a,b")
    with pytest.raises(ValueError):
        pvt("1/0,2")
def test_ft():
    v1=Vector2D(1,2)
    v2=Vector2D(3,4)
    res=calc(v1,v2)
    out=ft(v1,v2,res)
    assert "Vector 1: (1, 2)" in out
    assert "Vector 2: (3, 4)" in out
    assert "Sum: (4, 6)" in out