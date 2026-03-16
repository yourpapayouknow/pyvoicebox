
from ._bridge import call_matlab_function

def v_addnoise(*args, nout=1, **kwargs):
    return call_matlab_function('v_addnoise', *args, nout=nout, **kwargs)
