
from ._bridge import call_matlab_function

def distchar(*args, nout=1, **kwargs):
    return call_matlab_function('distchar', *args, nout=nout, **kwargs)
