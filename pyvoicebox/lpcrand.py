
from ._bridge import call_matlab_function

def lpcrand(*args, nout=1, **kwargs):
    return call_matlab_function('lpcrand', *args, nout=nout, **kwargs)
