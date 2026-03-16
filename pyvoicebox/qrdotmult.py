
from ._bridge import call_matlab_function

def qrdotmult(*args, nout=1, **kwargs):
    return call_matlab_function('qrdotmult', *args, nout=nout, **kwargs)
