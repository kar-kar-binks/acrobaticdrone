import mujoco
import mujoco.viewer
import numpy as np

model = mujoco.MjModel.from_xml_path("models/quadrotor.xml")
data = mujoco.MjData(model)

# reset camera so we actually see something
def setup_viewer(viewer):
    viewer.cam.type = mujoco.mjtCamera.mjCAMERA_TRACKING
    viewer.cam.trackbodyid = 0
    viewer.cam.distance = 2
    viewer.cam.azimuth = 90
    viewer.cam.elevation = -20

hover_thrust = 9.81 / 4

with mujoco.viewer.launch_passive(model, data) as viewer:
    setup_viewer(viewer)

    while viewer.is_running():
        thrust = hover_thrust * 1.05
        data.ctrl[:] = [thrust, thrust, thrust, thrust]

        mujoco.mj_step(model, data)
        viewer.sync()