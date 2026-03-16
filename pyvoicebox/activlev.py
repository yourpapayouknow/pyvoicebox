
from ._bridge import call_matlab_function

def activlev(*args, nout=1, **kwargs):
    return call_matlab_function('activlev', *args, nout=nout, **kwargs)
