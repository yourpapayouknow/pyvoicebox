
from ._bridge import call_matlab_function

def gaussmixk(*args, nout=1, **kwargs):
    return call_matlab_function('gaussmixk', *args, nout=nout, **kwargs)
