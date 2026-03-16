
from ._bridge import call_matlab_function

def v_gaussmixm(*args, nout=1, **kwargs):
    return call_matlab_function('v_gaussmixm', *args, nout=nout, **kwargs)
