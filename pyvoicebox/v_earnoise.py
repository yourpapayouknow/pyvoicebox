
from ._bridge import call_matlab_function

def v_earnoise(*args, nout=1, **kwargs):
    return call_matlab_function('v_earnoise', *args, nout=nout, **kwargs)
