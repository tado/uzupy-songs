from uzupy import *

setcps(120/240)

#reset_cycles()
d1 << (
  stack(
    s("uni*4").gain(1.1)
    , s("hc(9, 16, 5)")
    , s("~ cp").gain(1.3)
  )
  #.hpf(2000)
  .shape(0.3)
  .mul(gain(1.2))
)
d2 << (
  s("mrdk3(5, 16, 3)")
    .often(jux(rev))
    .n(irand(100))
    .off(mini("3, 11")/16, id)
    .gain(1.4)
)

scl = "hexDorian"
shift = 9
d3 << (
  s("superbass(9, 16)")
  .note((scale(scl, irand(19))))
  .add(note(-48))
  .add(note(shift))
  .voice(0.5)
  .legato("0.5 1.5")
  .lpf(sine.slow(4)
  .range(400, 8000))
  .resonance(0.3)
  .pan(sine.slow(6).range(0.1, 0.9))
  .gain(1.0)
)
d4 << (
  s("supersaw(9, 16, 5)")
  .voice(0.5)
  .note("c2")
  .add(note(shift))
  .add(note(scale(scl, "{0..19}%5")))
  .legato("0.5 1.5")
  .lpf(sine.slow(4).range(400, 12000)).resonance(0.3)
  .delay(1.0)
  .delaytime(mini("9")/16)
  .delayfeedback(0.25).lock(1)
  .pan(sine.slow(8).range(0.1, 0.9))
  .gain(1.0)
)

hush()

d3.solo()
d4.solo()

unsolo_all()