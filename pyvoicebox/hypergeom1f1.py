
from ._bridge import call_matlab_function

def hypergeom1f1(*args, nout=1, **kwargs):
    return call_matlab_function('hypergeom1f1', *args, nout=nout, **kwargs)
