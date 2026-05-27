"""
HK, 27/05/26
Metashape doesn't export markers and their corresponding image pixel coordinates along with image_names. Instead it exports as an XML with internal image id and other "not so useful in my case" info. 
This tool exports, img, point#, pixel_x, pixel_y, img_path (as this is the format accepted by RealityScan)+

To use: Go to Metashape (tested in v2.1.3) -> Tools -> Run Script -> Select this script
"""

import os
import Metashape

doc = Metashape.app.document
chunk = doc.chunk

if not chunk:
    print("Please open a project with an active chunk.")
else:
    path = Metashape.app.getSaveFileName("Specify output file area:", "markers.csv")
    
    if path:
        with open(path, "w") as f:
            # Header
            f.write("Image_Name, Marker_Name, Pixel_X, Pixel_Y, Image_Path\n")
            
            for marker in chunk.markers:
                # Loop through all cameras in the chunk to see where this marker is placed
                for camera in chunk.cameras:
                    # Get the specific projection for this camera
                    projection = marker.projections[camera]
                    
                    # If the projection exists, it means the marker is placed on this image
                    if projection is not None:
                        img_name = camera.label
                        img_path = camera.photo.path
                        
                        # Extract the 2D x and y coordinates safely
                        pixel_x = projection.coord[0]
                        pixel_y = projection.coord[1]
                        
                        # Write data row
                        f.write(f"{img_name}, {marker.label}, {pixel_x:.2f}, {pixel_y:.2f}, {img_path}\n")
                        
        print("Export finished successfully!")