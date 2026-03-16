
from ._bridge import call_matlab_function

def v_imagehomog(*args, nout=1, **kwargs):
    return call_matlab_function('v_imagehomog', *args, nout=nout, **kwargs)
