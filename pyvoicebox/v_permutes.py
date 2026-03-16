
from ._bridge import call_matlab_function

def v_permutes(*args, nout=1, **kwargs):
    return call_matlab_function('v_permutes', *args, nout=nout, **kwargs)
