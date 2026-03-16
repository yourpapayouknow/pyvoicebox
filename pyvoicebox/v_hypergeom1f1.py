
from ._bridge import call_matlab_function

def v_hypergeom1f1(*args, nout=1, **kwargs):
    return call_matlab_function('v_hypergeom1f1', *args, nout=nout, **kwargs)
