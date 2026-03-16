
from ._bridge import call_matlab_function

def v_gaussmix(*args, nout=1, **kwargs):
    return call_matlab_function('v_gaussmix', *args, nout=nout, **kwargs)
