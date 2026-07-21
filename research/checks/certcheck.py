def hTrunc(Q,i3,i5,i7,x):
    return (i3*x**3 % Q + (Q - x**4 % Q)
        + 16*i5*x**5 % Q + (Q - 32*i3*x**6 % Q)
        + 256*i7*x**7 % Q + (Q - 128*x**8 % Q)) % Q

def tiedPhase(Q,i3,i5,i7,A,Ap,v,x):
    return (A*hTrunc(Q,i3,i5,i7,x) % Q + (Q - Ap*hTrunc(Q,i3,i5,i7,(x+(Q-v%Q))%Q) % Q)) % Q

def l1_and_balanced(Q,Hf,phase):
    n=[0]*Q
    for x in range(Q):
        n[phase(x)]+=1
    a=[n[r]-n[Hf+r] for r in range(Hf)]
    l1=sum(abs(t) for t in a)
    return l1, all(t==0 for t in a)

import math
cases=[
 ("N10 rho3",1024,512,683,205,439,1,9,16,3,False),
 ("N10 rho2",1024,512,683,205,439,3,7,24,2,None),  # claimed l1^2<=64*2^12; but rho=2 should vanish?
 ("N10 rho1 bal",1024,512,683,205,439,1,3,4,1,True),
 ("N10 rho5",1024,512,683,205,439,1,33,64,5,False),
 ("N12 rho3",4096,2048,2731,3277,3511,1,9,16,3,False),
 ("N12 rho1 bal",4096,2048,2731,3277,3511,3,5,12,1,True),
 ("N12 rho2 bal",4096,2048,2731,3277,3511,1,5,8,2,True),
 ("N12 rho3b",4096,2048,2731,3277,3511,5,13,48,3,False),
 ("N12 rho5",4096,2048,2731,3277,3511,1,33,64,5,False),
]
for name,Q,Hf,i3,i5,i7,A,Ap,v,rho,balclaim in cases:
    N=Q.bit_length()-1
    l1,bal=l1_and_balanced(Q,Hf,lambda x: tiedPhase(Q,i3,i5,i7,A,Ap,v,x))
    bound=64*2**(N+rho)
    print(f"{name}: l1={l1} l1^2={l1*l1} bound={bound} ok={l1*l1<=bound} balanced={bal}")
