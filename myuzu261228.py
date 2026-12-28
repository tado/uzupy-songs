from uzupy import *
setcps(135/240)

reset_cycles()
d1 << (
  stack(
    s("bd(3, 8)").gain(1.2)
    , s("hc(9, 16, 5)")
    , s("~ cp").room(0.5)
  )
  .shape(0.3)
  .mul(gain(1.2))
)

d2 << (
  s("mrdk3(11, 16, 1)")
    .often(jux(rev))
    .n(irand(100))
    .off(mini("<5 7 9 11>")/16, id)
    .gain(1.2)
)

scl = "yu"
shift = 0
d3 << (
  s("superbass(9, 16)")
  .note((scale(scl, irand(19))))
  .add(note(-36))
  .add(note(shift))
  .voice(0.5)
  .legato("1.0 1.5")
  .lpf(sine.slow(4)
  .range(400, 8000))
  .resonance(0.3)
  .pan(rand)
  .gain(0.8)
)
d4 << (
  s("supersaw(11, 16, 1)")
  .voice(0.2)
  .note("c3")
  .add(note(shift))
  .add(note(scale(scl, "{0..12}%5")))
  .legato("0.5 1.0")
  .lpf(sine.slow(4).range(400, 12000)).resonance(0.3)
  .delay(1.0)
  .delaytime(mini("9")/16)
  .delayfeedback(0.25).lock(1)
  .gain(0.8)
)

hush()