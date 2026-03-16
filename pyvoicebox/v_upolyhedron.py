
from ._bridge import call_matlab_function

def v_upolyhedron(*args, nout=1, **kwargs):
    return call_matlab_function('v_upolyhedron', *args, nout=nout, **kwargs)
