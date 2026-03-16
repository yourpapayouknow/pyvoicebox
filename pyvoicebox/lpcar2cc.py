
from ._bridge import call_matlab_function

def lpcar2cc(*args, nout=1, **kwargs):
    return call_matlab_function('lpcar2cc', *args, nout=nout, **kwargs)
