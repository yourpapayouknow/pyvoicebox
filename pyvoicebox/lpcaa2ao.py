
from ._bridge import call_matlab_function

def lpcaa2ao(*args, nout=1, **kwargs):
    return call_matlab_function('lpcaa2ao', *args, nout=nout, **kwargs)
