
from ._bridge import call_matlab_function

def ccwarpf(*args, nout=1, **kwargs):
    return call_matlab_function('ccwarpf', *args, nout=nout, **kwargs)
