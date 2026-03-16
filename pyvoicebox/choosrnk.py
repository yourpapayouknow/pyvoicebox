
from ._bridge import call_matlab_function

def choosrnk(*args, nout=1, **kwargs):
    return call_matlab_function('choosrnk', *args, nout=nout, **kwargs)
