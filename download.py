# from roboflow import Roboflow
# rf = Roboflow(api_key="n7khpgIy1Lgg4QR1YaAI")
# project = rf.workspace("test-pzbxl").project("fire-smoke-yolov8")
# version = project.version(1)
# dataset = version.download("yolov8")

from roboflow import Roboflow
rf = Roboflow(api_key="n7khpgIy1Lgg4QR1YaAI")
project = rf.workspace("apu-jimbr").project("crack-uuasm")
version = project.version(3)
dataset = version.download("yolov8")
                