
# FlatlandBX Docker Environment

This repository contains a Dockerized environment with **Python 3.10**, **JupyterLab**, and **noVNC** for running graphical applications and robotic simulations.

## Build & Install

### Build the Docker Image

To build the Docker image, use the following command:

```bash
. ./b.sh
```

### Run the Docker Container

Start the container by running:

```bash
. ./r.sh
```

## Accessing JupyterLab

After starting the container, open JupyterLab by navigating to:

```
http://127.0.0.1:10101/?token=<your-token>
```

- **Note:** The Jupyter token changes each time the container starts. You can find it in the container logs upon running the container.

## Starting the VNC Server

Inside the Jupyter notebook terminal, run:

```bash
./start_vnc.sh 0
```

In a separate terminal in notebook, set the display environment variable:

```bash
export DISPLAY=:0
```

### Accessing VNC in the Browser

1. Open a new browser tab and navigate to:

   ```
   http://localhost:18080/vnc.html
   ```

2. If prompted for a password, enter the default password `123456` (or the one you set during the build).

## Running Example Scripts

To run example scripts within the Jupyter notebook:

1. Open a new terminal in the notebook.
2. Navigate to the `robotarium_python_simulator` examples directory:

   ```bash
   cd robotarium_python_simulator/rps/examples/plotting
   ```

3. Execute the example script:

   ```bash
   python barrier_certificates_with_plotting.py
   ```

4. Check the noVNC browser for simulation
