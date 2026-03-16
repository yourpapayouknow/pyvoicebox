
from ._bridge import call_matlab_function

def qrmult(*args, nout=1, **kwargs):
    return call_matlab_function('qrmult', *args, nout=nout, **kwargs)
