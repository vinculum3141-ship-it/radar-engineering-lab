import numpy as np
def range_resolution(bandwidth_hz,c=299_792_458.):
    if bandwidth_hz<=0: raise ValueError
    return c/(2*bandwidth_hz)
def ca_threshold(samples,index,guard,training,pfa):
    # training is per side. Input is linear power.
    x=np.asarray(samples,float)
    if not (0<pfa<1 and training>0 and guard>=0 and guard+training<=index<len(x)-guard-training):
        raise ValueError
    d=np.arange(guard+1,guard+training+1)
    n=2*training
    return n*(pfa**(-1/n)-1)*np.mean(np.r_[x[index-d],x[index+d]])
