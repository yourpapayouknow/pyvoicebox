
from ._bridge import call_matlab_function

def psychofunc(*args, nout=1, **kwargs):
    return call_matlab_function('psychofunc', *args, nout=nout, **kwargs)
