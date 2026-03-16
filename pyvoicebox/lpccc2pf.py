
from ._bridge import call_matlab_function

def lpccc2pf(*args, nout=1, **kwargs):
    return call_matlab_function('lpccc2pf', *args, nout=nout, **kwargs)
