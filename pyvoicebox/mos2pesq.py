
from ._bridge import call_matlab_function

def mos2pesq(*args, nout=1, **kwargs):
    return call_matlab_function('mos2pesq', *args, nout=nout, **kwargs)
