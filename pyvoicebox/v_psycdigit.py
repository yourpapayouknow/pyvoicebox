
from ._bridge import call_matlab_function

def v_psycdigit(*args, nout=1, **kwargs):
    return call_matlab_function('v_psycdigit', *args, nout=nout, **kwargs)
