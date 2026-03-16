
from ._bridge import call_matlab_function

def qrdivide(*args, nout=1, **kwargs):
    return call_matlab_function('qrdivide', *args, nout=nout, **kwargs)
