"""rodar.py na sala de estar (experimento 6). uso: python src/sala_rodar.py configs/e6_x.json"""
import runpy, pathlib, sala
sala.aplicar(); runpy.run_path(str(pathlib.Path(__file__).with_name("rodar.py")), run_name="__main__")
