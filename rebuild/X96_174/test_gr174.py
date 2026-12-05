"""Host-side policy regression model; not Android execution."""
import itertools, math
# Lower guard only; earlier structural checks and upper guard must still pass.
def old(vf,plan,dual):
    return (not dual and vf <= 1_000_000_000) or 5*plan >= vf
def new(vf,plan,dual,cam,mode,rollback):
    return old(vf,plan,dual) or (cam=='3' and mode==2 and not rollback)
n=0
for vf,plan,dual,cam,mode,rollback in itertools.product([1,1_000_000_000,1_000_000_001,5_000_000_000,10_000_000_000],[1,200_000_000,992_496_000,1_490_750_000,2_000_000_000,10_000_000_000],[False,True],['3','4','5','9',None],[0,1,2,3],[False,True]):
    a,b=old(vf,plan,dual),new(vf,plan,dual,cam,mode,rollback)
    assert a==b or (not a and b and cam=='3' and mode==2 and not rollback)
    assert b if cam=='3' and mode==2 and not rollback else a==b
    n+=1
print(n,'lower guard model cases PASS')
for planned,actual in [((9924960,100),(40000000,254)),((14907500,100),(59999986,329))]:
    print('Observed failure; expected new request',planned,'old sensor',actual,'old excess EV',round(math.log2(math.prod(actual)/math.prod(planned)),3))
