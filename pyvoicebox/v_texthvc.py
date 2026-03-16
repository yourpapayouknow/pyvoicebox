
from ._bridge import call_matlab_function

def v_texthvc(*args, nout=1, **kwargs):
    return call_matlab_function('v_texthvc', *args, nout=nout, **kwargs)
