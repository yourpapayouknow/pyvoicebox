
from ._bridge import call_matlab_function

def lpcdb2pf(*args, nout=1, **kwargs):
    return call_matlab_function('lpcdb2pf', *args, nout=nout, **kwargs)
