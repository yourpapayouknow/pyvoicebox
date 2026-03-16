
from ._bridge import call_matlab_function

def gaussmixd(*args, nout=1, **kwargs):
    return call_matlab_function('gaussmixd', *args, nout=nout, **kwargs)
