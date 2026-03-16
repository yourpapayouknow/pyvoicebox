
from ._bridge import call_matlab_function

def zerocros(*args, nout=1, **kwargs):
    return call_matlab_function('zerocros', *args, nout=nout, **kwargs)
