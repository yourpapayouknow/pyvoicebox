
from ._bridge import call_matlab_function

def lpccc2db(*args, nout=1, **kwargs):
    return call_matlab_function('lpccc2db', *args, nout=nout, **kwargs)
