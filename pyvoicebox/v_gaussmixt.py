
from ._bridge import call_matlab_function

def v_gaussmixt(*args, nout=1, **kwargs):
    return call_matlab_function('v_gaussmixt', *args, nout=nout, **kwargs)
