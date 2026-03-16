
from ._bridge import call_matlab_function

def lpcar2fm(*args, nout=1, **kwargs):
    return call_matlab_function('lpcar2fm', *args, nout=nout, **kwargs)
