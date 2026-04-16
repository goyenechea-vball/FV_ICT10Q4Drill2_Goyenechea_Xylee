from pyscript import display, document

import numpy as np

import matplotlib.pyplot as plt

def sample_numpy(e):

    document.getElementById("output").innerHTML = " "

    boxes = np.array(['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'])

    solid_boxes = np.array([1, 2, 3, 4, 5, 6, 7])

    plt.plot(boxes, solid_boxes)

    plt.title('Days of the Week')

    plt.show()