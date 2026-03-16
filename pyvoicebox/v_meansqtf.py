
from ._bridge import call_matlab_function

def v_meansqtf(*args, nout=1, **kwargs):
    return call_matlab_function('v_meansqtf', *args, nout=nout, **kwargs)
