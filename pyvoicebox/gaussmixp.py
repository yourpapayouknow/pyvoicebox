
from ._bridge import call_matlab_function

def gaussmixp(*args, nout=1, **kwargs):
    return call_matlab_function('gaussmixp', *args, nout=nout, **kwargs)
