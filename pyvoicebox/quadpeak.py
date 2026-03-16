
from ._bridge import call_matlab_function

def quadpeak(*args, nout=1, **kwargs):
    return call_matlab_function('quadpeak', *args, nout=nout, **kwargs)
