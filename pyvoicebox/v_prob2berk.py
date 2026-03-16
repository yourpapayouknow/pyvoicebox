
from ._bridge import call_matlab_function

def v_prob2berk(*args, nout=1, **kwargs):
    return call_matlab_function('v_prob2berk', *args, nout=nout, **kwargs)
