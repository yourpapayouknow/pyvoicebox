
from ._bridge import call_matlab_function

def lpcfq2zz(*args, nout=1, **kwargs):
    return call_matlab_function('lpcfq2zz', *args, nout=nout, **kwargs)
