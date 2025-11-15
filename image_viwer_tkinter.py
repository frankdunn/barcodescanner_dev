from __future__ import (absolute_import, division, print_function, unicode_literals)
try:
    from o2x5xx import ImageClient
except ModuleNotFoundError:
    from source.device.image_client import ImageClient
import sys
import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import tkinter as tk
import yaml

file_path = "config.yaml"
    
with open(file_path, "r") as file:
    config_data = yaml.safe_load(file)
           
print("Configuration data from config.yaml: ",config_data)

try:
    from o2x5xx import O2x5xxPCICDevice
except ModuleNotFoundError:
    
    from source.pcic.client import O2x5xxPCICDevice
import sys

#address = '192.168.2.197'
address = (config_data['barcodescanner']['ipaddress'])
print('barcodescanner ip ' , address)

# create grabber
image_client = ImageClient(address=address, port=50010, timeout=None)
image_client.turn_process_interface_output_on_or_off(7)

    # create figures
figs = [image_client.make_figure(i) for i in range(image_client.number_images)]

def update_fig(*args):
    if args[3]:
        image_client.read_next_frames()
    image = args[2]
    idx = args[1]
    image.set_array(image_client.frames[idx])
        
    return image,


    # List of animation objects for tracking
anim = []

    # Animate the figures
flag = True

for i, frame_figure in enumerate(figs):
    fig, ax, im = frame_figure
    anim.append(animation.FuncAnimation(fig, update_fig, interval=10, blit=True, fargs=[i, im, flag, ]))

    # With more than 3 images, the image synchronization is poor
    if image_client.number_images >= 3:
        flag = False



def activateEan13():
    Ean13NewValue = ean13Entry.get()
    if str.isnumeric(Ean13NewValue):
        print('numeric check pass')
    else:
        #ui.notify('string may only contain numeric characters ', close_button='Ok')
        print('numeric check fail:  ',Ean13NewValue )
        return
    if(len(Ean13NewValue)!=13):   
        #ui.notify('check string length: ' + str(len(Ean13NewValue)), close_button='Ok')
        return
    with O2x5xxPCICDevice(address, port=50010) as pcic:
        print("activate application 1 for ean13 codes")
        pcic.activate_application(1) 
        pcic.overwrite_data_of_a_string(0, Ean13NewValue)
        print("set pcic string 0 to : ",Ean13NewValue)
        pcic.close()
                 
def activateEan8():
    Ean8NewValue = ean8Entry.get()
    if str.isnumeric(Ean8NewValue):
        print('numeric check pass')
    else:
        #ui.notify('string may only contain numeric characters ', close_button='Ok')
        print('numeric check fail')
        return
    if(len(Ean8NewValue)!=8):   
        #ui.notify('check string length: ' + str(len(Ean8NewValue)), close_button='Ok')
        return
    with O2x5xxPCICDevice(address, port=50010) as pcic:
        print("activate application 2 for ean8 codes")
        pcic.activate_application(2)
        pcic.overwrite_data_of_a_string(1, Ean8NewValue)
        print("set pcic string 1 to : ",Ean8NewValue)
        pcic.close()
                                 

root = tk.Tk()
root.geometry("1024x800")
root.title("Ifm Scanner")
ean13textVar=tk.StringVar(root)
ean8textVar=tk.StringVar(root)
ean13Button = tk.Button(root,text="Activate EAN13", font=("Arial", 20),command=activateEan13)
ean13Button.grid(row=0, column=0, padx=5, pady=5)
ean13Entry = tk.Entry(root,textvariable=ean13textVar,font=("Arial", 20), text="ean13 codecontent")
ean13Entry.grid(row=0, column=1, padx=5, pady=5)
ean8Button = tk.Button(root,text="Activate EAN8",font=("Arial", 20),command=activateEan8)
ean8Button.grid(row=1, column=0, padx=5, pady=5)
ean8Entry = tk.Entry(root,textvariable=ean8textVar,font=("Arial", 20),text="ean8 codecontent")
ean8Entry.grid(row=1, column=1, padx=5, pady=5)
canvas = FigureCanvasTkAgg(fig,master=root)
canvas_widget = canvas.get_tk_widget()
canvas_widget.grid(row=2, column=0, padx=5, pady=5)

root.mainloop()
