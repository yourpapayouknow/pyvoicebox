
from ._bridge import call_matlab_function

def lpcpp2cw(*args, nout=1, **kwargs):
    return call_matlab_function('lpcpp2cw', *args, nout=nout, **kwargs)
