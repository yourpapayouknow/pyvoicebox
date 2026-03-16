
from ._bridge import call_matlab_function

def frq2erb(*args, nout=1, **kwargs):
    return call_matlab_function('frq2erb', *args, nout=nout, **kwargs)
