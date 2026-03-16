
from ._bridge import call_matlab_function

def v_sprintsi(*args, nout=1, **kwargs):
    return call_matlab_function('v_sprintsi', *args, nout=nout, **kwargs)
