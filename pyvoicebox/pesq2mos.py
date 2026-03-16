
from ._bridge import call_matlab_function

def pesq2mos(*args, nout=1, **kwargs):
    return call_matlab_function('pesq2mos', *args, nout=nout, **kwargs)
