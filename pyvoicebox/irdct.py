
from ._bridge import call_matlab_function

def irdct(*args, nout=1, **kwargs):
    return call_matlab_function('irdct', *args, nout=nout, **kwargs)
