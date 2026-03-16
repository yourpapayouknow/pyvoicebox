
from ._bridge import call_matlab_function

def lpcar2rr(*args, nout=1, **kwargs):
    return call_matlab_function('lpcar2rr', *args, nout=nout, **kwargs)
