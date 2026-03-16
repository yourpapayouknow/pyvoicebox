
from ._bridge import call_matlab_function

def gaussmixm(*args, nout=1, **kwargs):
    return call_matlab_function('gaussmixm', *args, nout=nout, **kwargs)
