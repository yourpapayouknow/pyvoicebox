
from ._bridge import call_matlab_function

def entropy(*args, nout=1, **kwargs):
    return call_matlab_function('entropy', *args, nout=nout, **kwargs)
