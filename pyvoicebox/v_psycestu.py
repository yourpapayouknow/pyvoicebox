
from ._bridge import call_matlab_function

def v_psycestu(*args, nout=1, **kwargs):
    return call_matlab_function('v_psycestu', *args, nout=nout, **kwargs)
