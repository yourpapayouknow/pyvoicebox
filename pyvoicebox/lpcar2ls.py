
from ._bridge import call_matlab_function

def lpcar2ls(*args, nout=1, **kwargs):
    return call_matlab_function('lpcar2ls', *args, nout=nout, **kwargs)
