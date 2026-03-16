
from ._bridge import call_matlab_function

def v_qrpermute(*args, nout=1, **kwargs):
    return call_matlab_function('v_qrpermute', *args, nout=nout, **kwargs)
