
from ._bridge import call_matlab_function

def lpcar2pf(*args, nout=1, **kwargs):
    return call_matlab_function('lpcar2pf', *args, nout=nout, **kwargs)
