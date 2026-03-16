
from ._bridge import call_matlab_function

def lpcar2zz(*args, nout=1, **kwargs):
    return call_matlab_function('lpcar2zz', *args, nout=nout, **kwargs)
