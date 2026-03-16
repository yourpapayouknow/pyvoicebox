
from ._bridge import call_matlab_function

def v_distitar(*args, nout=1, **kwargs):
    return call_matlab_function('v_distitar', *args, nout=nout, **kwargs)
