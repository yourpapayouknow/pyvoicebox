
from ._bridge import call_matlab_function

def lpcar2rf(*args, nout=1, **kwargs):
    return call_matlab_function('lpcar2rf', *args, nout=nout, **kwargs)
