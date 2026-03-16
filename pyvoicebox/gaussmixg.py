
from ._bridge import call_matlab_function

def gaussmixg(*args, nout=1, **kwargs):
    return call_matlab_function('gaussmixg', *args, nout=nout, **kwargs)
