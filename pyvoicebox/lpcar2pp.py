
from ._bridge import call_matlab_function

def lpcar2pp(*args, nout=1, **kwargs):
    return call_matlab_function('lpcar2pp', *args, nout=nout, **kwargs)
