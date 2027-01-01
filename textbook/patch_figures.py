#!/usr/bin/env python3
"""Copy ../tex/*/*.tex to figsrc/ applying small, book-wide normalisations so that
symbols look identical in every figure (the originals in ../tex are never modified):
  * all flip-flop symbols use one size (flipflops/scale = FF_SCALE);
  * stray global scale keys that change gate size are removed.
Edit FF_SCALE or add rules in PATCHES to change the look of all figures at once."""
import glob,os,re,sys
FF_SCALE='0.85'
# Logic gates: figures are typeset at 0.75 of natural size and gates are drawn at scale GATE,
# so every gate prints at the same size. A figure that has to be shrunk further to fit the
# page gets a larger GATE_SCALE (GATE * 0.75 / its typesetting factor).
GATE=0.7
# Inverters and buffers are drawn smaller than gates (relative to GATE).
INVERTER=0.55
# Wiring adjustments needed at the common gate size: (old text, new text) per source file.
FIXES={
 'l02_simplified_circuit':[(r'(NOT) at (0.5, 0.28) {};',r'(NOT) at ([xshift=-1.6cm]OR.in 1) {};'),
                           (r'\node[not port, scale=0.5]',r'\node[not port, scale=0.5, anchor=out]')],
 'l05_magnitude_comparator':[(r'node[left] {$A_',r'node[left, yshift=3pt] {$A_'),
                             (r'node[left] {$B_',r'node[left, yshift=-3pt] {$B_')],
 'l06_sequence_detector_circuit':[(r'-- ++(12, 0) coordinate (x_far_right) |- (AND_y.in 2);',
                                   r'-- ([xshift=-4mm]AND_y.in 2 |- x_bus_bot) |- (AND_y.in 2);')],
}
GATE_SCALE={'l08_modulo_6_circuit':0.75,
            'l10_ec1_datapath':0.86,'l10_ec2_datapath':0.95}
src='../tex'; dst='figsrc'
book='figbook'   # book-only layouts that replace the ../tex file of the same name
os.makedirs(dst,exist_ok=True)
for path in sorted(glob.glob(os.path.join(src,'*','*.tex'))):   # ../tex/<lecture>/<name>.tex
    fn=os.path.basename(path)
    own=os.path.join(book,fn)
    t=open(own if os.path.exists(own) else path).read()
    o=t
    t=re.sub(r'^[ \t]*\\ctikzset\{flipflops/scale=[0-9.]+\}[ \t]*\n','',t,flags=re.M)
    body=re.sub(r'%.*','',t)
    if re.search(r'muxdemux|dipchip',body) and not re.search(r'flipflop',body):
        t=t.replace('\\begin{document}','\\begin{document}\n\\makeatletter\\def\\pgf@circ@font@tiny{\\footnotesize}\\makeatother',1)
    for old,new in FIXES.get(fn[:-4],[]):
        assert old in t,(fn,old)
        t=t.replace(old,new)
    # one logic-gate size in the whole book: drop per-figure and per-gate scales, then set one value
    if re.search(r'\b(and|or|nand|nor|xor|xnor|not) port\b|\bbuffer\b',body):
        t=re.sub(r'^[ \t]*logic ports/scale=[0-9.]+,?[ \t]*\n','',t,flags=re.M)
        t=re.sub(r'logic ports/scale=[0-9.]+,?[ \t]*','',t)
        t=re.sub(r'[\[{][^\[\]{}]*\b(?:(?:and|or|nand|nor|xor|xnor|not) port|buffer)\b[^\[\]{}]*[\]}]',
                 lambda m:re.sub(r',\s*scale=[0-9.]+|scale=[0-9.]+\s*,','',m.group(0)),t)
        # inverters: one relative size; text inside gates: small enough to fit
        t=re.sub(r'(?<=\[)(not port|buffer port|buffer)\b',lambda m:m.group(1)+', scale=%s'%INVERTER,t)
        t=re.sub(r'(?<=\[)((?:and|or|nand|nor|xor|xnor) port)\b',r'\1, font=\\scriptsize',t)
        g=GATE_SCALE.get(fn[:-4],GATE)
        t=t.replace('\\begin{document}','\\begin{document}\n\\ctikzset{logic ports=ieee, logic ports/scale=%s}'%g,1)
    if re.search(r'flipflop',body):
        t=t.replace('\\begin{document}','\\begin{document}\n\\ctikzset{flipflops/scale=%s, multipoles/flipflop/font=\\small}\n\\makeatletter\\def\\pgf@circ@font@tiny{\\footnotesize}\\makeatother'%FF_SCALE,1)
    if fn in ('l04_multiplier_4x4.tex','l07_serial_transfer.tex','l07_serial_adder.tex'):
        t=t.replace('font=\\tiny','font=\\footnotesize')
    t=t.replace('\\ctikzset{logic ports=ieee, scale=0.7}','\\ctikzset{logic ports=ieee}')
    dstf=os.path.join(dst,fn)
    if not os.path.exists(dstf) or open(dstf).read()!=t:
        open(dstf,'w').write(t)
print('patched sources in',dst)
