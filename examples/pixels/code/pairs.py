import layers3
import raster
import sampling
import subpixels
import robot_arm
import cpu
import memory_read
import insertion_sort
import reflections
import frustum

def draw(progress=0.7,pair=0):
    view(-9,9,-4,4)
    if pair==0:
        camera(55,27,24,(0,0,0),30)
        cpu.cpu(0,-5,0,0.65,progress)
        frustum.frustum(0,5,0,0.6,progress)
    if pair==1:
        raster.raster(-4.5,0,0.55,progress)
        sampling.sampling(4.5,0,0.55,progress)
    if pair==2:
        memory_read.memory_read(-4.5,0,0.55,progress)
        insertion_sort.insertion_sort(4.5,0,0.55,progress)
    if pair==3:
        subpixels.subpixels(-4.5,0,0.55,progress)
        robot_arm.robot_arm(2,-0.9,0.65,progress)
    if pair==4:
        camera(66,15,21,(0,0,0),30)
        layers3.layers3(0,-5,0,0.65)
        reflections.light_path(4.5,0,0.55,progress)
