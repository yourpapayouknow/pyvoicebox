
from ._bridge import call_matlab_function

def tilefigs(*args, nout=1, **kwargs):
    return call_matlab_function('tilefigs', *args, nout=nout, **kwargs)
