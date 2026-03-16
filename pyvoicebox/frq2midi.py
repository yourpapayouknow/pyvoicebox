
from ._bridge import call_matlab_function

def frq2midi(*args, nout=1, **kwargs):
    return call_matlab_function('frq2midi', *args, nout=nout, **kwargs)
