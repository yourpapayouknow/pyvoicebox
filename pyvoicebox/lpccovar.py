
from ._bridge import call_matlab_function

def lpccovar(*args, nout=1, **kwargs):
    return call_matlab_function('lpccovar', *args, nout=nout, **kwargs)
