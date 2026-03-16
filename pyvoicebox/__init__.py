"""pyvoicebox: Python wrappers for VOICEBOX MATLAB functions via oct2py."""

from .Contents import Contents
from .activlev import activlev
from .activlevg import activlevg
from .atan2sc import atan2sc
from .axisenlarge import axisenlarge
from .bark2frq import bark2frq
from .berk2prob import berk2prob
from .besselratio import besselratio
from .besselratioi import besselratioi
from .bitsprec import bitsprec
from .cblabel import cblabel
from .ccwarpf import ccwarpf
from .cent2frq import cent2frq
from .cep2pow import cep2pow
from .choosenk import choosenk
from .choosrnk import choosrnk
from .convfft import convfft
from .correlogram import correlogram
from .distchar import distchar
from .distchpf import distchpf
from .disteusq import disteusq
from .distisar import distisar
from .distispf import distispf
from .distitar import distitar
from .distitpf import distitpf
from .ditherq import ditherq
from .dlyapsq import dlyapsq
from .dualdiag import dualdiag
from .dypsa import dypsa
from .enframe import enframe
from .entropy import entropy
from .erb2frq import erb2frq
from .estnoiseg import estnoiseg
from .estnoisem import estnoisem
from .ewgrpdel import ewgrpdel
from .fig2emf import fig2emf
from .fig2pdf import fig2pdf
from .figbolden import figbolden
from .filtbankm import filtbankm
from .filterbank import filterbank
from .finishat import finishat
from .fopenmkd import fopenmkd
from .frac2bin import frac2bin
from .fram2wav import fram2wav
from .frq2bark import frq2bark
from .frq2cent import frq2cent
from .frq2erb import frq2erb
from .frq2mel import frq2mel
from .frq2midi import frq2midi
from .fxpefac import fxpefac
from .fxrapt import fxrapt
from .gammabank import gammabank
from .gammalns import gammalns
from .gausprod import gausprod
from .gaussmix import gaussmix
from .gaussmixd import gaussmixd
from .gaussmixg import gaussmixg
from .gaussmixk import gaussmixk
from .gaussmixm import gaussmixm
from .gaussmixp import gaussmixp
from .gaussmixt import gaussmixt
from .glotlf import glotlf
from .glotros import glotros
from .gmmlpdf import gmmlpdf
from .histndim import histndim
from .hostipinfo import hostipinfo
from .huffman import huffman
from .hypergeom1f1 import hypergeom1f1
from .imagehomog import imagehomog
from .importsii import importsii
from .irdct import irdct
from .irfft import irfft
from .kmeanhar import kmeanhar
from .kmeanlbg import kmeanlbg
from .lambda2rgb import lambda2rgb
from .ldatrace import ldatrace
from .lin2pcma import lin2pcma
from .lin2pcmu import lin2pcmu
from .lognmpdf import lognmpdf
from .logsum import logsum
from .lpcaa2ao import lpcaa2ao
from .lpcaa2dl import lpcaa2dl
from .lpcaa2rf import lpcaa2rf
from .lpcao2rf import lpcao2rf
from .lpcar2am import lpcar2am
from .lpcar2cc import lpcar2cc
from .lpcar2db import lpcar2db
from .lpcar2ff import lpcar2ff
from .lpcar2fm import lpcar2fm
from .lpcar2im import lpcar2im
from .lpcar2ls import lpcar2ls
from .lpcar2pf import lpcar2pf
from .lpcar2pp import lpcar2pp
from .lpcar2ra import lpcar2ra
from .lpcar2rf import lpcar2rf
from .lpcar2rr import lpcar2rr
from .lpcar2zz import lpcar2zz
from .lpcauto import lpcauto
from .lpcbwexp import lpcbwexp
from .lpccc2ar import lpccc2ar
from .lpccc2cc import lpccc2cc
from .lpccc2db import lpccc2db
from .lpccc2ff import lpccc2ff
from .lpccc2pf import lpccc2pf
from .lpcconv import lpcconv
from .lpccovar import lpccovar
from .lpccw2zz import lpccw2zz
from .lpcdb2pf import lpcdb2pf
from .lpcdl2aa import lpcdl2aa
from .lpcff2pf import lpcff2pf
from .lpcfq2zz import lpcfq2zz
from .lpcifilt import lpcifilt
from .lpcim2ar import lpcim2ar
from .lpcis2rf import lpcis2rf
from .lpcla2rf import lpcla2rf
from .lpclo2rf import lpclo2rf
from .lpcls2ar import lpcls2ar
from .lpcpf2cc import lpcpf2cc
from .lpcpf2ff import lpcpf2ff
from .lpcpf2rr import lpcpf2rr
from .lpcpp2cw import lpcpp2cw
from .lpcpp2pz import lpcpp2pz
from .lpcpz2zz import lpcpz2zz
from .lpcra2ar import lpcra2ar
from .lpcra2pf import lpcra2pf
from .lpcra2pp import lpcra2pp
from .lpcrand import lpcrand
from .lpcrf2aa import lpcrf2aa
from .lpcrf2ao import lpcrf2ao
from .lpcrf2ar import lpcrf2ar
from .lpcrf2is import lpcrf2is
from .lpcrf2la import lpcrf2la
from .lpcrf2lo import lpcrf2lo
from .lpcrf2rr import lpcrf2rr
from .lpcrr2am import lpcrr2am
from .lpcrr2ar import lpcrr2ar
from .lpcss2zz import lpcss2zz
from .lpcstable import lpcstable
from .lpczz2ar import lpczz2ar
from .lpczz2cc import lpczz2cc
from .lpczz2ss import lpczz2ss
from .m2htmlpwd import m2htmlpwd
from .maxfilt import maxfilt
from .maxgauss import maxgauss
from .meansqtf import meansqtf
from .mel2frq import mel2frq
from .melbankm import melbankm
from .melcepst import melcepst
from .midi2frq import midi2frq
from .minspane import minspane
from .mintrace import mintrace
from .modspect import modspect
from .momfilt import momfilt
from .mos2pesq import mos2pesq
from .nearnonz import nearnonz
from .normcdflog import normcdflog
from .overlapadd import overlapadd
from .paramsetch import paramsetch
from .pcma2lin import pcma2lin
from .pcmu2lin import pcmu2lin
from .pdfmoments import pdfmoments
from .peak2dquad import peak2dquad
from .permutes import permutes
from .pesq2mos import pesq2mos
from .phon2sone import phon2sone
from .polygonarea import polygonarea
from .polygonwind import polygonwind
from .polygonxline import polygonxline
from .potsband import potsband
from .pow2cep import pow2cep
from .prob2berk import prob2berk
from .psycdigit import psycdigit
from .psycest import psycest
from .psycestu import psycestu
from .psychofunc import psychofunc
from .qrabs import qrabs
from .qrdivide import qrdivide
from .qrdotdiv import qrdotdiv
from .qrdotmult import qrdotmult
from .qrmult import qrmult
from .qrpermute import qrpermute
from .quadpeak import quadpeak
from .randfilt import randfilt
from .randiscr import randiscr
from .randvec import randvec
from .rdct import rdct
from .readaif import readaif
from .readau import readau
from .readcnx import readcnx
from .readflac import readflac
from .readhtk import readhtk
from .readsfs import readsfs
from .readsph import readsph
from .readwav import readwav
from .rectifyhomog import rectifyhomog
from .regexfiles import regexfiles
from .rfft import rfft
from .rhartley import rhartley
from .rnsubset import rnsubset
from .rotation import rotation
from .rotax2qr import rotax2qr
from .roteu2qr import roteu2qr
from .roteu2ro import roteu2ro
from .rotmc2qc import rotmc2qc
from .rotmr2qr import rotmr2qr
from .rotpl2ro import rotpl2ro
from .rotqc2mc import rotqc2mc
from .rotqc2qr import rotqc2qr
from .rotqr2ax import rotqr2ax
from .rotqr2eu import rotqr2eu
from .rotqr2mr import rotqr2mr
from .rotqr2qc import rotqr2qc
from .rotqr2ro import rotqr2ro
from .rotqrmean import rotqrmean
from .rotqrvec import rotqrvec
from .rotro2eu import rotro2eu
from .rotro2pl import rotro2pl
from .rotro2qr import rotro2qr
from .rsfft import rsfft
from .sapisynth import sapisynth
from .schmitt import schmitt
from .sigalign import sigalign
from .skew3d import skew3d
from .snrseg import snrseg
from .sone2phon import sone2phon
from .soundspeed import soundspeed
from .specsub import specsub
from .specsubm import specsubm
from .spendred import spendred
from .spgrambw import spgrambw
from .sphrharm import sphrharm
from .sprintcpx import sprintcpx
from .sprintsi import sprintsi
from .ssubmmse import ssubmmse
from .ssubmmsev import ssubmmsev
from .stdspectrum import stdspectrum
from .stoi2prob import stoi2prob
from .teager import teager
from .texthvc import texthvc
from .tilefigs import tilefigs
from .txalign import txalign
from .unixwhich import unixwhich
from .upolyhedron import upolyhedron
from .usasi import usasi
from .v_activlev import v_activlev
from .v_activlevg import v_activlevg
from .v_addnoise import v_addnoise
from .v_atan2sc import v_atan2sc
from .v_axisenlarge import v_axisenlarge
from .v_bark2frq import v_bark2frq
from .v_berk2prob import v_berk2prob
from .v_besratinv0 import v_besratinv0
from .v_besselratio import v_besselratio
from .v_besselratioi import v_besselratioi
from .v_bitsprec import v_bitsprec
from .v_cblabel import v_cblabel
from .v_ccwarpf import v_ccwarpf
from .v_cent2frq import v_cent2frq
from .v_cep2pow import v_cep2pow
from .v_chimv import v_chimv
from .v_choosenk import v_choosenk
from .v_choosrnk import v_choosrnk
from .v_colormap import v_colormap
from .v_convfft import v_convfft
from .v_correlogram import v_correlogram
from .v_distchar import v_distchar
from .v_distchpf import v_distchpf
from .v_disteusq import v_disteusq
from .v_distisar import v_distisar
from .v_distispf import v_distispf
from .v_distitar import v_distitar
from .v_distitpf import v_distitpf
from .v_ditherq import v_ditherq
from .v_dlyapsq import v_dlyapsq
from .v_dualdiag import v_dualdiag
from .v_dypsa import v_dypsa
from .v_earnoise import v_earnoise
from .v_enframe import v_enframe
from .v_entropy import v_entropy
from .v_erb2frq import v_erb2frq
from .v_estnoiseg import v_estnoiseg
from .v_estnoisem import v_estnoisem
from .v_ewgrpdel import v_ewgrpdel
from .v_fig2emf import v_fig2emf
from .v_fig2pdf import v_fig2pdf
from .v_figbolden import v_figbolden
from .v_filtbankm import v_filtbankm
from .v_filterbank import v_filterbank
from .v_findpeaks import v_findpeaks
from .v_finishat import v_finishat
from .v_fopenmkd import v_fopenmkd
from .v_frac2bin import v_frac2bin
from .v_fram2wav import v_fram2wav
from .v_frq2bark import v_frq2bark
from .v_frq2cent import v_frq2cent
from .v_frq2erb import v_frq2erb
from .v_frq2mel import v_frq2mel
from .v_frq2midi import v_frq2midi
from .v_fxpefac import v_fxpefac
from .v_fxrapt import v_fxrapt
from .v_gammabank import v_gammabank
from .v_gammalns import v_gammalns
from .v_gausprod import v_gausprod
from .v_gaussmix import v_gaussmix
from .v_gaussmixb import v_gaussmixb
from .v_gaussmixd import v_gaussmixd
from .v_gaussmixg import v_gaussmixg
from .v_gaussmixk import v_gaussmixk
from .v_gaussmixm import v_gaussmixm
from .v_gaussmixp import v_gaussmixp
from .v_gaussmixt import v_gaussmixt
from .v_glotlf import v_glotlf
from .v_glotros import v_glotros
from .v_gmmlpdf import v_gmmlpdf
from .v_histndim import v_histndim
from .v_horizdiff import v_horizdiff
from .v_hostipinfo import v_hostipinfo
from .v_huffman import v_huffman
from .v_hypergeom1f1 import v_hypergeom1f1
from .v_imagehomog import v_imagehomog
from .v_importsii import v_importsii
from .v_interval import v_interval
from .v_irdct import v_irdct
from .v_irfft import v_irfft
from .v_istftw import v_istftw
from .v_kmeanhar import v_kmeanhar
from .v_kmeanlbg import v_kmeanlbg
from .v_kmeans import v_kmeans
from .v_lambda2rgb import v_lambda2rgb
from .v_ldatrace import v_ldatrace
from .v_lin2pcma import v_lin2pcma
from .v_lin2pcmu import v_lin2pcmu
from .v_lognmpdf import v_lognmpdf
from .v_logsum import v_logsum
from .v_lpcaa2ao import v_lpcaa2ao
from .v_lpcaa2dl import v_lpcaa2dl
from .v_lpcaa2rf import v_lpcaa2rf
from .v_lpcao2rf import v_lpcao2rf
from .v_lpcar2am import v_lpcar2am
from .v_lpcar2cc import v_lpcar2cc
from .v_lpcar2db import v_lpcar2db
from .v_lpcar2ff import v_lpcar2ff
from .v_lpcar2fm import v_lpcar2fm
from .v_lpcar2im import v_lpcar2im
from .v_lpcar2ls import v_lpcar2ls
from .v_lpcar2pf import v_lpcar2pf
from .v_lpcar2pp import v_lpcar2pp
from .v_lpcar2ra import v_lpcar2ra
from .v_lpcar2rf import v_lpcar2rf
from .v_lpcar2rr import v_lpcar2rr
from .v_lpcar2zz import v_lpcar2zz
from .v_lpcauto import v_lpcauto
from .v_lpcbwexp import v_lpcbwexp
from .v_lpccc2ar import v_lpccc2ar
from .v_lpccc2cc import v_lpccc2cc
from .v_lpccc2db import v_lpccc2db
from .v_lpccc2ff import v_lpccc2ff
from .v_lpccc2pf import v_lpccc2pf
from .v_lpcconv import v_lpcconv
from .v_lpccovar import v_lpccovar
from .v_lpccw2zz import v_lpccw2zz
from .v_lpcdb2pf import v_lpcdb2pf
from .v_lpcdl2aa import v_lpcdl2aa
from .v_lpcff2pf import v_lpcff2pf
from .v_lpcfq2zz import v_lpcfq2zz
from .v_lpcifilt import v_lpcifilt
from .v_lpcim2ar import v_lpcim2ar
from .v_lpcis2rf import v_lpcis2rf
from .v_lpcla2rf import v_lpcla2rf
from .v_lpclo2rf import v_lpclo2rf
from .v_lpcls2ar import v_lpcls2ar
from .v_lpcpf2cc import v_lpcpf2cc
from .v_lpcpf2ff import v_lpcpf2ff
from .v_lpcpf2rr import v_lpcpf2rr
from .v_lpcpp2cw import v_lpcpp2cw
from .v_lpcpp2pz import v_lpcpp2pz
from .v_lpcpz2zz import v_lpcpz2zz
from .v_lpcra2ar import v_lpcra2ar
from .v_lpcra2pf import v_lpcra2pf
from .v_lpcra2pp import v_lpcra2pp
from .v_lpcrand import v_lpcrand
from .v_lpcrf2aa import v_lpcrf2aa
from .v_lpcrf2ao import v_lpcrf2ao
from .v_lpcrf2ar import v_lpcrf2ar
from .v_lpcrf2is import v_lpcrf2is
from .v_lpcrf2la import v_lpcrf2la
from .v_lpcrf2lo import v_lpcrf2lo
from .v_lpcrf2rr import v_lpcrf2rr
from .v_lpcrr2am import v_lpcrr2am
from .v_lpcrr2ar import v_lpcrr2ar
from .v_lpcss2zz import v_lpcss2zz
from .v_lpcstable import v_lpcstable
from .v_lpczz2ar import v_lpczz2ar
from .v_lpczz2cc import v_lpczz2cc
from .v_lpczz2ss import v_lpczz2ss
from .v_m2htmlpwd import v_m2htmlpwd
from .v_maxfilt import v_maxfilt
from .v_maxgauss import v_maxgauss
from .v_meansqtf import v_meansqtf
from .v_mel2frq import v_mel2frq
from .v_melbankm import v_melbankm
from .v_melcepst import v_melcepst
from .v_midi2frq import v_midi2frq
from .v_minspane import v_minspane
from .v_mintrace import v_mintrace
from .v_modspect import v_modspect
from .v_modsym import v_modsym
from .v_momfilt import v_momfilt
from .v_mos2pesq import v_mos2pesq
from .v_nearnonz import v_nearnonz
from .v_normcdflog import v_normcdflog
from .v_overlapadd import v_overlapadd
from .v_paramsetch import v_paramsetch
from .v_pcma2lin import v_pcma2lin
from .v_pcmu2lin import v_pcmu2lin
from .v_pdfmoments import v_pdfmoments
from .v_peak2dquad import v_peak2dquad
from .v_permutes import v_permutes
from .v_pesq2mos import v_pesq2mos
from .v_phon2sone import v_phon2sone
from .v_polygonarea import v_polygonarea
from .v_polygonwind import v_polygonwind
from .v_polygonxline import v_polygonxline
from .v_potsband import v_potsband
from .v_pow2cep import v_pow2cep
from .v_ppmvu import v_ppmvu
from .v_prob2berk import v_prob2berk
from .v_psycdigit import v_psycdigit
from .v_psycest import v_psycest
from .v_psycestu import v_psycestu
from .v_psychofunc import v_psychofunc
from .v_qrabs import v_qrabs
from .v_qrdivide import v_qrdivide
from .v_qrdotdiv import v_qrdotdiv
from .v_qrdotmult import v_qrdotmult
from .v_qrmult import v_qrmult
from .v_qrpermute import v_qrpermute
from .v_quadpeak import v_quadpeak
from .v_randfilt import v_randfilt
from .v_randiscr import v_randiscr
from .v_randvec import v_randvec
from .v_rangelim import v_rangelim
from .v_rdct import v_rdct
from .v_readaif import v_readaif
from .v_readau import v_readau
from .v_readcnx import v_readcnx
from .v_readflac import v_readflac
from .v_readhtk import v_readhtk
from .v_readsfs import v_readsfs
from .v_readsph import v_readsph
from .v_readwav import v_readwav
from .v_rectifyhomog import v_rectifyhomog
from .v_regexfiles import v_regexfiles
from .v_resample import v_resample
from .v_rfft import v_rfft
from .v_rhartley import v_rhartley
from .v_rnsubset import v_rnsubset
from .v_rootstab import v_rootstab
from .v_rotation import v_rotation
from .v_rotax2qr import v_rotax2qr
from .v_roteu2qr import v_roteu2qr
from .v_roteu2ro import v_roteu2ro
from .v_roteucode import v_roteucode
from .v_rotlu2ro import v_rotlu2ro
from .v_rotmc2qc import v_rotmc2qc
from .v_rotmr2qr import v_rotmr2qr
from .v_rotpl2ro import v_rotpl2ro
from .v_rotqc2mc import v_rotqc2mc
from .v_rotqc2qr import v_rotqc2qr
from .v_rotqr2ax import v_rotqr2ax
from .v_rotqr2eu import v_rotqr2eu
from .v_rotqr2mr import v_rotqr2mr
from .v_rotqr2qc import v_rotqr2qc
from .v_rotqr2ro import v_rotqr2ro
from .v_rotqrmean import v_rotqrmean
from .v_rotqrvec import v_rotqrvec
from .v_rotro2eu import v_rotro2eu
from .v_rotro2lu import v_rotro2lu
from .v_rotro2pl import v_rotro2pl
from .v_rotro2qr import v_rotro2qr
from .v_rsfft import v_rsfft
from .v_sapisynth import v_sapisynth
from .v_schmitt import v_schmitt
from .v_sigalign import v_sigalign
from .v_sigma import v_sigma
from .v_skew3d import v_skew3d
from .v_snrseg import v_snrseg
from .v_sone2phon import v_sone2phon
from .v_sort import v_sort
from .v_soundspeed import v_soundspeed
from .v_specsub import v_specsub
from .v_specsubm import v_specsubm
from .v_spendred import v_spendred
from .v_spgrambw import v_spgrambw
from .v_sphrharm import v_sphrharm
from .v_sprintcpx import v_sprintcpx
from .v_sprintsi import v_sprintsi
from .v_ssubmmse import v_ssubmmse
from .v_ssubmmsev import v_ssubmmsev
from .v_stdspectrum import v_stdspectrum
from .v_stftw import v_stftw
from .v_stoi2prob import v_stoi2prob
from .v_teager import v_teager
from .v_texthvc import v_texthvc
from .v_tilefigs import v_tilefigs
from .v_txalign import v_txalign
from .v_unixwhich import v_unixwhich
from .v_upolyhedron import v_upolyhedron
from .v_usasi import v_usasi
from .v_vadsohn import v_vadsohn
from .v_voicebox import v_voicebox
from .v_voicebox_update import v_voicebox_update
from .v_vonmisespdf import v_vonmisespdf
from .v_windinfo import v_windinfo
from .v_windows import v_windows
from .v_winenvar import v_winenvar
from .v_writehtk import v_writehtk
from .v_writewav import v_writewav
from .v_xtickint import v_xtickint
from .v_xticksi import v_xticksi
from .v_xyzticksi import v_xyzticksi
from .v_ytickint import v_ytickint
from .v_yticksi import v_yticksi
from .v_zerocros import v_zerocros
from .v_zerotrim import v_zerotrim
from .v_zoomfft import v_zoomfft
from .vadsohn import vadsohn
from .voicebox import voicebox
from .vonmisespdf import vonmisespdf
from .wavread import wavread
from .wavwrite import wavwrite
from .winenvar import winenvar
from .writehtk import writehtk
from .writewav import writewav
from .xticksi import xticksi
from .xyzticksi import xyzticksi
from .yticksi import yticksi
from .zerocros import zerocros
from .zerotrim import zerotrim
from .zoomfft import zoomfft

__all__ = [
    'Contents',
    'activlev',
    'activlevg',
    'atan2sc',
    'axisenlarge',
    'bark2frq',
    'berk2prob',
    'besselratio',
    'besselratioi',
    'bitsprec',
    'cblabel',
    'ccwarpf',
    'cent2frq',
    'cep2pow',
    'choosenk',
    'choosrnk',
    'convfft',
    'correlogram',
    'distchar',
    'distchpf',
    'disteusq',
    'distisar',
    'distispf',
    'distitar',
    'distitpf',
    'ditherq',
    'dlyapsq',
    'dualdiag',
    'dypsa',
    'enframe',
    'entropy',
    'erb2frq',
    'estnoiseg',
    'estnoisem',
    'ewgrpdel',
    'fig2emf',
    'fig2pdf',
    'figbolden',
    'filtbankm',
    'filterbank',
    'finishat',
    'fopenmkd',
    'frac2bin',
    'fram2wav',
    'frq2bark',
    'frq2cent',
    'frq2erb',
    'frq2mel',
    'frq2midi',
    'fxpefac',
    'fxrapt',
    'gammabank',
    'gammalns',
    'gausprod',
    'gaussmix',
    'gaussmixd',
    'gaussmixg',
    'gaussmixk',
    'gaussmixm',
    'gaussmixp',
    'gaussmixt',
    'glotlf',
    'glotros',
    'gmmlpdf',
    'histndim',
    'hostipinfo',
    'huffman',
    'hypergeom1f1',
    'imagehomog',
    'importsii',
    'irdct',
    'irfft',
    'kmeanhar',
    'kmeanlbg',
    'lambda2rgb',
    'ldatrace',
    'lin2pcma',
    'lin2pcmu',
    'lognmpdf',
    'logsum',
    'lpcaa2ao',
    'lpcaa2dl',
    'lpcaa2rf',
    'lpcao2rf',
    'lpcar2am',
    'lpcar2cc',
    'lpcar2db',
    'lpcar2ff',
    'lpcar2fm',
    'lpcar2im',
    'lpcar2ls',
    'lpcar2pf',
    'lpcar2pp',
    'lpcar2ra',
    'lpcar2rf',
    'lpcar2rr',
    'lpcar2zz',
    'lpcauto',
    'lpcbwexp',
    'lpccc2ar',
    'lpccc2cc',
    'lpccc2db',
    'lpccc2ff',
    'lpccc2pf',
    'lpcconv',
    'lpccovar',
    'lpccw2zz',
    'lpcdb2pf',
    'lpcdl2aa',
    'lpcff2pf',
    'lpcfq2zz',
    'lpcifilt',
    'lpcim2ar',
    'lpcis2rf',
    'lpcla2rf',
    'lpclo2rf',
    'lpcls2ar',
    'lpcpf2cc',
    'lpcpf2ff',
    'lpcpf2rr',
    'lpcpp2cw',
    'lpcpp2pz',
    'lpcpz2zz',
    'lpcra2ar',
    'lpcra2pf',
    'lpcra2pp',
    'lpcrand',
    'lpcrf2aa',
    'lpcrf2ao',
    'lpcrf2ar',
    'lpcrf2is',
    'lpcrf2la',
    'lpcrf2lo',
    'lpcrf2rr',
    'lpcrr2am',
    'lpcrr2ar',
    'lpcss2zz',
    'lpcstable',
    'lpczz2ar',
    'lpczz2cc',
    'lpczz2ss',
    'm2htmlpwd',
    'maxfilt',
    'maxgauss',
    'meansqtf',
    'mel2frq',
    'melbankm',
    'melcepst',
    'midi2frq',
    'minspane',
    'mintrace',
    'modspect',
    'momfilt',
    'mos2pesq',
    'nearnonz',
    'normcdflog',
    'overlapadd',
    'paramsetch',
    'pcma2lin',
    'pcmu2lin',
    'pdfmoments',
    'peak2dquad',
    'permutes',
    'pesq2mos',
    'phon2sone',
    'polygonarea',
    'polygonwind',
    'polygonxline',
    'potsband',
    'pow2cep',
    'prob2berk',
    'psycdigit',
    'psycest',
    'psycestu',
    'psychofunc',
    'qrabs',
    'qrdivide',
    'qrdotdiv',
    'qrdotmult',
    'qrmult',
    'qrpermute',
    'quadpeak',
    'randfilt',
    'randiscr',
    'randvec',
    'rdct',
    'readaif',
    'readau',
    'readcnx',
    'readflac',
    'readhtk',
    'readsfs',
    'readsph',
    'readwav',
    'rectifyhomog',
    'regexfiles',
    'rfft',
    'rhartley',
    'rnsubset',
    'rotation',
    'rotax2qr',
    'roteu2qr',
    'roteu2ro',
    'rotmc2qc',
    'rotmr2qr',
    'rotpl2ro',
    'rotqc2mc',
    'rotqc2qr',
    'rotqr2ax',
    'rotqr2eu',
    'rotqr2mr',
    'rotqr2qc',
    'rotqr2ro',
    'rotqrmean',
    'rotqrvec',
    'rotro2eu',
    'rotro2pl',
    'rotro2qr',
    'rsfft',
    'sapisynth',
    'schmitt',
    'sigalign',
    'skew3d',
    'snrseg',
    'sone2phon',
    'soundspeed',
    'specsub',
    'specsubm',
    'spendred',
    'spgrambw',
    'sphrharm',
    'sprintcpx',
    'sprintsi',
    'ssubmmse',
    'ssubmmsev',
    'stdspectrum',
    'stoi2prob',
    'teager',
    'texthvc',
    'tilefigs',
    'txalign',
    'unixwhich',
    'upolyhedron',
    'usasi',
    'v_activlev',
    'v_activlevg',
    'v_addnoise',
    'v_atan2sc',
    'v_axisenlarge',
    'v_bark2frq',
    'v_berk2prob',
    'v_besratinv0',
    'v_besselratio',
    'v_besselratioi',
    'v_bitsprec',
    'v_cblabel',
    'v_ccwarpf',
    'v_cent2frq',
    'v_cep2pow',
    'v_chimv',
    'v_choosenk',
    'v_choosrnk',
    'v_colormap',
    'v_convfft',
    'v_correlogram',
    'v_distchar',
    'v_distchpf',
    'v_disteusq',
    'v_distisar',
    'v_distispf',
    'v_distitar',
    'v_distitpf',
    'v_ditherq',
    'v_dlyapsq',
    'v_dualdiag',
    'v_dypsa',
    'v_earnoise',
    'v_enframe',
    'v_entropy',
    'v_erb2frq',
    'v_estnoiseg',
    'v_estnoisem',
    'v_ewgrpdel',
    'v_fig2emf',
    'v_fig2pdf',
    'v_figbolden',
    'v_filtbankm',
    'v_filterbank',
    'v_findpeaks',
    'v_finishat',
    'v_fopenmkd',
    'v_frac2bin',
    'v_fram2wav',
    'v_frq2bark',
    'v_frq2cent',
    'v_frq2erb',
    'v_frq2mel',
    'v_frq2midi',
    'v_fxpefac',
    'v_fxrapt',
    'v_gammabank',
    'v_gammalns',
    'v_gausprod',
    'v_gaussmix',
    'v_gaussmixb',
    'v_gaussmixd',
    'v_gaussmixg',
    'v_gaussmixk',
    'v_gaussmixm',
    'v_gaussmixp',
    'v_gaussmixt',
    'v_glotlf',
    'v_glotros',
    'v_gmmlpdf',
    'v_histndim',
    'v_horizdiff',
    'v_hostipinfo',
    'v_huffman',
    'v_hypergeom1f1',
    'v_imagehomog',
    'v_importsii',
    'v_interval',
    'v_irdct',
    'v_irfft',
    'v_istftw',
    'v_kmeanhar',
    'v_kmeanlbg',
    'v_kmeans',
    'v_lambda2rgb',
    'v_ldatrace',
    'v_lin2pcma',
    'v_lin2pcmu',
    'v_lognmpdf',
    'v_logsum',
    'v_lpcaa2ao',
    'v_lpcaa2dl',
    'v_lpcaa2rf',
    'v_lpcao2rf',
    'v_lpcar2am',
    'v_lpcar2cc',
    'v_lpcar2db',
    'v_lpcar2ff',
    'v_lpcar2fm',
    'v_lpcar2im',
    'v_lpcar2ls',
    'v_lpcar2pf',
    'v_lpcar2pp',
    'v_lpcar2ra',
    'v_lpcar2rf',
    'v_lpcar2rr',
    'v_lpcar2zz',
    'v_lpcauto',
    'v_lpcbwexp',
    'v_lpccc2ar',
    'v_lpccc2cc',
    'v_lpccc2db',
    'v_lpccc2ff',
    'v_lpccc2pf',
    'v_lpcconv',
    'v_lpccovar',
    'v_lpccw2zz',
    'v_lpcdb2pf',
    'v_lpcdl2aa',
    'v_lpcff2pf',
    'v_lpcfq2zz',
    'v_lpcifilt',
    'v_lpcim2ar',
    'v_lpcis2rf',
    'v_lpcla2rf',
    'v_lpclo2rf',
    'v_lpcls2ar',
    'v_lpcpf2cc',
    'v_lpcpf2ff',
    'v_lpcpf2rr',
    'v_lpcpp2cw',
    'v_lpcpp2pz',
    'v_lpcpz2zz',
    'v_lpcra2ar',
    'v_lpcra2pf',
    'v_lpcra2pp',
    'v_lpcrand',
    'v_lpcrf2aa',
    'v_lpcrf2ao',
    'v_lpcrf2ar',
    'v_lpcrf2is',
    'v_lpcrf2la',
    'v_lpcrf2lo',
    'v_lpcrf2rr',
    'v_lpcrr2am',
    'v_lpcrr2ar',
    'v_lpcss2zz',
    'v_lpcstable',
    'v_lpczz2ar',
    'v_lpczz2cc',
    'v_lpczz2ss',
    'v_m2htmlpwd',
    'v_maxfilt',
    'v_maxgauss',
    'v_meansqtf',
    'v_mel2frq',
    'v_melbankm',
    'v_melcepst',
    'v_midi2frq',
    'v_minspane',
    'v_mintrace',
    'v_modspect',
    'v_modsym',
    'v_momfilt',
    'v_mos2pesq',
    'v_nearnonz',
    'v_normcdflog',
    'v_overlapadd',
    'v_paramsetch',
    'v_pcma2lin',
    'v_pcmu2lin',
    'v_pdfmoments',
    'v_peak2dquad',
    'v_permutes',
    'v_pesq2mos',
    'v_phon2sone',
    'v_polygonarea',
    'v_polygonwind',
    'v_polygonxline',
    'v_potsband',
    'v_pow2cep',
    'v_ppmvu',
    'v_prob2berk',
    'v_psycdigit',
    'v_psycest',
    'v_psycestu',
    'v_psychofunc',
    'v_qrabs',
    'v_qrdivide',
    'v_qrdotdiv',
    'v_qrdotmult',
    'v_qrmult',
    'v_qrpermute',
    'v_quadpeak',
    'v_randfilt',
    'v_randiscr',
    'v_randvec',
    'v_rangelim',
    'v_rdct',
    'v_readaif',
    'v_readau',
    'v_readcnx',
    'v_readflac',
    'v_readhtk',
    'v_readsfs',
    'v_readsph',
    'v_readwav',
    'v_rectifyhomog',
    'v_regexfiles',
    'v_resample',
    'v_rfft',
    'v_rhartley',
    'v_rnsubset',
    'v_rootstab',
    'v_rotation',
    'v_rotax2qr',
    'v_roteu2qr',
    'v_roteu2ro',
    'v_roteucode',
    'v_rotlu2ro',
    'v_rotmc2qc',
    'v_rotmr2qr',
    'v_rotpl2ro',
    'v_rotqc2mc',
    'v_rotqc2qr',
    'v_rotqr2ax',
    'v_rotqr2eu',
    'v_rotqr2mr',
    'v_rotqr2qc',
    'v_rotqr2ro',
    'v_rotqrmean',
    'v_rotqrvec',
    'v_rotro2eu',
    'v_rotro2lu',
    'v_rotro2pl',
    'v_rotro2qr',
    'v_rsfft',
    'v_sapisynth',
    'v_schmitt',
    'v_sigalign',
    'v_sigma',
    'v_skew3d',
    'v_snrseg',
    'v_sone2phon',
    'v_sort',
    'v_soundspeed',
    'v_specsub',
    'v_specsubm',
    'v_spendred',
    'v_spgrambw',
    'v_sphrharm',
    'v_sprintcpx',
    'v_sprintsi',
    'v_ssubmmse',
    'v_ssubmmsev',
    'v_stdspectrum',
    'v_stftw',
    'v_stoi2prob',
    'v_teager',
    'v_texthvc',
    'v_tilefigs',
    'v_txalign',
    'v_unixwhich',
    'v_upolyhedron',
    'v_usasi',
    'v_vadsohn',
    'v_voicebox',
    'v_voicebox_update',
    'v_vonmisespdf',
    'v_windinfo',
    'v_windows',
    'v_winenvar',
    'v_writehtk',
    'v_writewav',
    'v_xtickint',
    'v_xticksi',
    'v_xyzticksi',
    'v_ytickint',
    'v_yticksi',
    'v_zerocros',
    'v_zerotrim',
    'v_zoomfft',
    'vadsohn',
    'voicebox',
    'vonmisespdf',
    'wavread',
    'wavwrite',
    'winenvar',
    'writehtk',
    'writewav',
    'xticksi',
    'xyzticksi',
    'yticksi',
    'zerocros',
    'zerotrim',
    'zoomfft',
]
