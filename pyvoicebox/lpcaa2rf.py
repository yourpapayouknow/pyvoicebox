
from ._bridge import call_matlab_function

def lpcaa2rf(*args, nout=1, **kwargs):
    return call_matlab_function('lpcaa2rf', *args, nout=nout, **kwargs)
