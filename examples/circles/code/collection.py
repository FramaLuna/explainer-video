import epicycles
import linear_map
import vector_sum
import riemann
import number_line
import koch
import central_angle
import binomial

def draw(progress=0.7):
    view(-10,10,-6,6)
    epicycles.epicycles(-7,2,0.61,progress)
    linear_map.linear_map(-2,2,0.61,progress)
    vector_sum.vector_sum(2,2,0.61,progress)
    riemann.riemann(5.35,2,0.61,progress)
    number_line.number_line(-7,-3,0.61,progress)
    koch.koch(-2,-3,0.61,progress)
    central_angle.central_angle(3,-3,0.61,progress)
    binomial.binomial(7,-3,0.61,progress)
