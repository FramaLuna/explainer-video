import neuron
import pore
import membrane
import cell
import dna
import molecule
import virion
import sprout
import population
import planet

def draw(index=0):
    view(-10,10,-5,5)
    if index==0:
        neuron.neuron(0.5,0,0.9)
    if index==1:
        camera(15,14,10,fov=35)
        pore.pore(0.25,0,0,0.8)
    if index==2:
        membrane.membrane(0.5,0,0.9)
    if index==3:
        cell.cell(0.5,0,0.9)
    if index==4:
        dna.dna(0.5,0,0.9)
    if index==5:
        camera(15,14,5,fov=35)
        molecule.molecule(0.25,0,0,0.8)
    if index==6:
        virion.virion(0.5,0,0.9)
    if index==7:
        sprout.sprout(0.5,0,0.9)
    if index==8:
        population.population(0.5,0,0.9)
    if index==9:
        planet.planet(0.5,0,0.9)
