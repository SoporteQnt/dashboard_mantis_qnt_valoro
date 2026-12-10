import os 
import shutil


class Explorer: 

    def __init__(self):
        pass

    def move_files(self,listToMove,path_output,path_input): 
        try:
            print("Moviendo archivos procesados")
            try:
                origin = os.path.join(path_input,listToMove)
                destination = os.path.join(path_output,listToMove)
                shutil.move(origin,destination)
            except PermissionError:
                print(f"Permisos denegados al mover: {listToMove}")
            except FileNotFoundError:
                print(f"No existe archivo: {origin}")
            except Exception as e:
                print(f"Error Inesperado: {e}")
        except Exception as e:
            print(f"Error Inesperado: {e}")
        finally:
            print("Archivos movidos satisfactoriamente")
