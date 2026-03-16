
from ._bridge import call_matlab_function

def lpcss2zz(*args, nout=1, **kwargs):
    return call_matlab_function('lpcss2zz', *args, nout=nout, **kwargs)
