
from ._bridge import call_matlab_function

def lpcdl2aa(*args, nout=1, **kwargs):
    return call_matlab_function('lpcdl2aa', *args, nout=nout, **kwargs)
