
from ._bridge import call_matlab_function

def v_axisenlarge(*args, nout=1, **kwargs):
    return call_matlab_function('v_axisenlarge', *args, nout=nout, **kwargs)
