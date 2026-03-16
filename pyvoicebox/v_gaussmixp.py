
from ._bridge import call_matlab_function

def v_gaussmixp(*args, nout=1, **kwargs):
    return call_matlab_function('v_gaussmixp', *args, nout=nout, **kwargs)
