import gear
import spring
import pendulum
import pulley
import circuit
import wave
import gas
import electric_field
import lens
import piston
def draw(progress=0):
    view(-10,10,-6,6)
    gear.wheel(-8,3,1,12,360*progress)
    spring.coil(-5,3,4,0.5)
    pendulum.pendulum(1,4,2)
    pulley.pulley(4,4,0.6)
    wave.wave(6,3,3,0.6)
    gas.gas(-9,-4,4,2)
    electric_field.electric_field(-2,-3,1)
    lens.lens(3,-3,1,1.5)
    circuit.circuit(0,0,1,progress)
    piston.piston(8,-4,0.6,progress)
