
from ._bridge import call_matlab_function

def ssubmmse(*args, nout=1, **kwargs):
    return call_matlab_function('ssubmmse', *args, nout=nout, **kwargs)
