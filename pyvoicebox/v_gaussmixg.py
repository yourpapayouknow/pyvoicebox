
from ._bridge import call_matlab_function

def v_gaussmixg(*args, nout=1, **kwargs):
    return call_matlab_function('v_gaussmixg', *args, nout=nout, **kwargs)
