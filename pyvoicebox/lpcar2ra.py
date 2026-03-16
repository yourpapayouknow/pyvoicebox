
from ._bridge import call_matlab_function

def lpcar2ra(*args, nout=1, **kwargs):
    return call_matlab_function('lpcar2ra', *args, nout=nout, **kwargs)
