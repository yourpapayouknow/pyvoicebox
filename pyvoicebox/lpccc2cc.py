
from ._bridge import call_matlab_function

def lpccc2cc(*args, nout=1, **kwargs):
    return call_matlab_function('lpccc2cc', *args, nout=nout, **kwargs)
