
from ._bridge import call_matlab_function

def v_regexfiles(*args, nout=1, **kwargs):
    return call_matlab_function('v_regexfiles', *args, nout=nout, **kwargs)
