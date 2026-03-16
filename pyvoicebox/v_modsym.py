
from ._bridge import call_matlab_function

def v_modsym(*args, nout=1, **kwargs):
    return call_matlab_function('v_modsym', *args, nout=nout, **kwargs)
