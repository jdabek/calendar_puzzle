import numpy as np
import matplotlib.pyplot as plt
from pypdf import PdfWriter
import os

def gridA():
    size1 = 6
    size2 = 4
    grid = [[0 for j in range(size2)] for i in range(size1)]
    for i in range(size1):
        for j in range(size2):
            k = 0
            if np.mod(i,2) == 0:
                k = 1+i/2+j*3
            else:
                k = 12+(i+1)/2+j*3
            grid[i][j] = int(k)
    return grid

def gridB():
    size1 = 6
    size2 = 4
    grid = [[0 for j in range(size2)] for i in range(size1)]
    for i in range(size1):
        for j in range(size2):
            k = 0
            if np.mod(j,2) == 0:
                k = 1+j/2+i*2
            else:
                k = 12+(j+1)/2+i*2
            grid[i][j] = int(k)
    return grid

def rotate(grid, r):
    size1 = len(grid)
    size2 = len(grid[0])
    out = [[0 for j in range(size2)] for i in range(size1)]
    for i in range(size1):
        for j in range(size2):
            out[i][j] = int(np.mod(grid[i][j]-1+r, 24)+1)
    return out

def printGrid(imname, grid, r, showHidden=False):
    plt.clf()
    fig, ax = plt.subplots()
    fig.subplots_adjust(left=0, right=0.5, bottom=0, top=0.9)
    size1 = len(grid)
    size2 = len(grid[0])
    for k in range(size2+1):
        plt.plot([k-0.5]*2, [-0.5, size1-0.5], 'k-')
    for k in range(size1+1):
        plt.plot([-0.5, size2-0.5], [k-0.5]*2, 'k-')
    dtheta = 0.01
    theta = np.arange(0, 2.0*np.pi, dtheta)
    plt.plot(size2-1+0.4*np.cos(theta), 0.4*np.sin(theta), 'k-')
    for i in range(size1):
        for j in range(size2):
            color = 'lightgray'
            if grid[i][j] <= r:
                color = 'black'
            if grid[i][j] <= r or showHidden:
                ax.text(j, size1-1.03-i, grid[i][j], c=color, va='center', ha='center', size=20)
    ax.axis('off')
    ax.axis('equal')
    ax.set_xlim(-1, size2)
    ax.set_ylim(-1, size1)
    plt.savefig('tmp/' + imname + '.pdf', dpi=300, bbox_inches='tight')
    plt.close()

def mergePdfs(filenames, out):
    merger = PdfWriter()

    for pdf in filenames:
        merger.append('tmp/' + pdf + '.pdf')

    with open(out + '.pdf', 'wb') as output_file:
        merger.write(output_file)

    merger.close()

os.mkdir('tmp')

ga = gridA()
gb = gridB()

print(ga)
print(gb)

calendars_a = []
calendars_b = []
calendars_a_solutions = []
calendars_b_solutions = []
for r in range(1, 25):
    ra = rotate(ga, r)
    rb = rotate(gb, r)
    rs = '{:0{}d}'.format(r, 2)
    calendars_a.append('calendars_a' + rs)
    calendars_b.append('calendars_b' + rs)
    calendars_a_solutions.append('calendars_a_solutions' + rs)
    calendars_b_solutions.append('calendars_b_solutions' + rs)
    printGrid(calendars_a[-1], ra, r)
    printGrid(calendars_b[-1], rb, r)
    printGrid(calendars_a_solutions[-1], ra, r, True)
    printGrid(calendars_b_solutions[-1], rb, r, True)

mergePdfs(calendars_a, 'calendars_a')
mergePdfs(calendars_b, 'calendars_b')
mergePdfs(calendars_a_solutions, 'calendars_a_solutions')
mergePdfs(calendars_b_solutions, 'calendars_b_solutions')
