
from ._bridge import call_matlab_function

def fram2wav(*args, nout=1, **kwargs):
    return call_matlab_function('fram2wav', *args, nout=nout, **kwargs)
