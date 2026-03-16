
from ._bridge import call_matlab_function

def v_cep2pow(*args, nout=1, **kwargs):
    return call_matlab_function('v_cep2pow', *args, nout=nout, **kwargs)
