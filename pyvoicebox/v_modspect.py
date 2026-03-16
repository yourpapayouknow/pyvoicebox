
from ._bridge import call_matlab_function

def v_modspect(*args, nout=1, **kwargs):
    return call_matlab_function('v_modspect', *args, nout=nout, **kwargs)
