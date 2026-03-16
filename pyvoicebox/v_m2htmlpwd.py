
from ._bridge import call_matlab_function

def v_m2htmlpwd(*args, nout=1, **kwargs):
    return call_matlab_function('v_m2htmlpwd', *args, nout=nout, **kwargs)
