
from ._bridge import call_matlab_function

def v_frac2bin(*args, nout=1, **kwargs):
    return call_matlab_function('v_frac2bin', *args, nout=nout, **kwargs)
