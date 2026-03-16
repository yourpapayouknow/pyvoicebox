
from ._bridge import call_matlab_function

def gaussmix(*args, nout=1, **kwargs):
    return call_matlab_function('gaussmix', *args, nout=nout, **kwargs)
