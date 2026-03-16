
from ._bridge import call_matlab_function

def v_gaussmixb(*args, nout=1, **kwargs):
    return call_matlab_function('v_gaussmixb', *args, nout=nout, **kwargs)
