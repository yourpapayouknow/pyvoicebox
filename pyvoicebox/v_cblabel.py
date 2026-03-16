
from ._bridge import call_matlab_function

def v_cblabel(*args, nout=1, **kwargs):
    return call_matlab_function('v_cblabel', *args, nout=nout, **kwargs)
