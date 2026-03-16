
from ._bridge import call_matlab_function

def gammabank(*args, nout=1, **kwargs):
    return call_matlab_function('gammabank', *args, nout=nout, **kwargs)
