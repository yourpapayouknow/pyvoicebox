
from ._bridge import call_matlab_function

def v_pow2cep(*args, nout=1, **kwargs):
    return call_matlab_function('v_pow2cep', *args, nout=nout, **kwargs)
