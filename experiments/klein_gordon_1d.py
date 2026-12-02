#!/usr/bin/env python3
"""Classical 1+1D Klein-Gordon field on a fixed periodic flat background.

This is a conventional scalar-field benchmark, not a quantum-gravity or
spacetime-emergence model. It evolves a Gaussian initial profile, monitors
energy, and measures a spatially smeared field autocorrelation.
Only the Python standard library is required.
"""
from __future__ import annotations
import argparse, csv, math
from pathlib import Path

def field_acceleration(phi: list[float], dx: float, mass: float) -> list[float]:
    n=len(phi)
    return [(phi[(i+1)%n]-2.0*phi[i]+phi[(i-1)%n])/(dx*dx)-mass*mass*phi[i] for i in range(n)]

def field_energy(phi: list[float], momentum: list[float], dx: float, mass: float) -> float:
    n=len(phi)
    total=0.0
    for i in range(n):
        gradient=(phi[(i+1)%n]-phi[i])/dx
        total += 0.5*momentum[i]**2 + 0.5*gradient**2 + 0.5*mass**2*phi[i]**2
    return dx*total

def normalized_autocorrelation(values: list[float], max_lag: int) -> list[float]:
    n=len(values)
    if n<2 or max_lag<0 or max_lag>=n: raise ValueError('invalid correlation range')
    mean=sum(values)/n
    centered=[v-mean for v in values]
    variance=sum(v*v for v in centered)/n
    if variance<=0: raise ValueError('observable has zero variance')
    return [sum(centered[i]*centered[i+lag] for i in range(n-lag))/(n-lag)/variance for lag in range(max_lag+1)]

def simulate(nx: int=256, dx: float=0.1, dt: float=0.05, steps: int=4000,
             mass: float=1.0, width: float=0.5, max_lag: int=1000):
    if nx<8 or dx<=0 or dt<=0 or steps<2 or mass<0 or width<=0:
        raise ValueError('require nx>=8, dx>0, dt>0, steps>=2, mass>=0, width>0')
    if max_lag<0 or max_lag>=steps:
        raise ValueError('max_lag must be nonnegative and smaller than steps')
    dt_limit=2.0/math.sqrt(mass*mass+4.0/(dx*dx))
    if dt>dt_limit:
        raise ValueError(f'leapfrog stability bound exceeded: dt must be <= {dt_limit:.8g}')

    x=[(i-nx//2)*dx for i in range(nx)]
    phi=[math.exp(-xx*xx/(2.0*width*width)) for xx in x]
    momentum=[0.0]*nx
    initial_energy=field_energy(phi,momentum,dx,mass)

    # Kick-drift leapfrog: momentum is stored at half time steps.
    acceleration=field_acceleration(phi,dx,mass)
    momentum=[momentum[i]+0.5*dt*acceleration[i] for i in range(nx)]

    # Normalized Gaussian spatial smearing window, integral f dx = 1.
    sample_width=2.0*width
    weights=[math.exp(-xx*xx/(2.0*sample_width*sample_width)) for xx in x]
    normalization=sum(weights)*dx
    weights=[w/normalization for w in weights]

    observable=[]
    energy_history=[]
    for step in range(steps):
        observable.append(dx*sum(weights[i]*phi[i] for i in range(nx)))
        phi_new=[phi[i]+dt*momentum[i] for i in range(nx)]
        acceleration_new=field_acceleration(phi_new,dx,mass)
        momentum_new=[momentum[i]+dt*acceleration_new[i] for i in range(nx)]
        phi,momentum=phi_new,momentum_new
        if (step+1)%10==0 or step==steps-1:
            acceleration_now=field_acceleration(phi,dx,mass)
            momentum_center=[momentum[i]-0.5*dt*acceleration_now[i] for i in range(nx)]
            energy_history.append((step+1,field_energy(phi,momentum_center,dx,mass)))

    corr=normalized_autocorrelation(observable,max_lag)
    return x,observable,corr,energy_history,initial_energy

def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--nx',type=int,default=256)
    parser.add_argument('--dx',type=float,default=0.1)
    parser.add_argument('--dt',type=float,default=0.05)
    parser.add_argument('--steps',type=int,default=4000)
    parser.add_argument('--mass',type=float,default=1.0)
    parser.add_argument('--width',type=float,default=0.5)
    parser.add_argument('--max-lag',type=int,default=1000)
    parser.add_argument('--output',type=Path,default=Path('klein_gordon_persistence.csv'))
    args=parser.parse_args()
    _,_,corr,energy_history,e0=simulate(args.nx,args.dx,args.dt,args.steps,args.mass,args.width,args.max_lag)
    with args.output.open('w',newline='',encoding='utf-8') as handle:
        writer=csv.writer(handle)
        writer.writerow(['lag','time','smeared_field_autocorrelation'])
        for lag,value in enumerate(corr): writer.writerow([lag,f'{lag*args.dt:.10g}',f'{value:.12g}'])
    final_energy=energy_history[-1][1]
    relative_drift=(final_energy-e0)/e0 if e0 else 0.0
    print(f'initial_energy={e0:.12g}')
    print(f'final_energy={final_energy:.12g}')
    print(f'relative_energy_drift={relative_drift:.8g}')
    print(f'C(0)={corr[0]:.12g}')
    print(f'output={args.output}')

if __name__=='__main__': main()
