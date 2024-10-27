
# FlatlandBX Docker Environment

This repository provides a Dockerized environment equipped with **Python 3.10**, **JupyterLab**, and **noVNC** to support graphical applications and robotic simulations.

---

## Table of Contents
- [Build & Installation](#build--installation)
- [Starting the Environment](#starting-the-environment)
- [Accessing JupyterLab](#accessing-jupyterlab)
- [Starting and Accessing VNC](#starting-and-accessing-vnc)
  - [Accessing VNC in the Browser](#accessing-vnc-in-the-browser)
  - [Accessing VNC in a VNC Viewer Client](#accessing-vnc-in-a-vnc-viewer-client)
- [Running Example Scripts](#running-example-scripts)

---

## Build & Installation

### Build the Docker Image

To build the Docker image, use:

```bash
./b.sh
```

### Run the Docker Container

Start the container in detached mode:

```bash
./r.sh
```

- **Note:** The container will run in the background.

---

## Accessing JupyterLab

Once the container is running, you can access JupyterLab in one of two ways:

1. **Open in the Browser**:
   ```bash
   ./jupyter.sh
   ```
   - **Note:** This script will automatically open JupyterLab in your default browser.

2. **Open in VS Code**:
   ```bash
   ./jupyter_vs_code.sh
   ```
   - **Note:** This script will start JupyterLab without launching a browser and open **VS Code**. Ensure that the `code` command is set up in your system’s PATH for this to work.

---

## Starting and Accessing VNC

### Enter the Running Container

To access the container shell, run (locally or jupyterlab):

```bash
./exec.sh
```

### Start the VNC Server

Once inside the container, start the VNC server with:

```bash
./start_vnc.sh 0
```

- **Note:** This will set up VNC on display `:0` by default.

#### Optional: Custom Display

To change the display, set the `DISPLAY` environment variable first:

```bash
export DISPLAY=:<your_display_number>
./start_vnc.sh <your_display_number>
```

---

### Accessing VNC in the Browser

1. Open a new browser tab and go to:

   ```
   http://localhost:18080/vnc.html
   ```

2. **Password**: The default password is `123456` (unless you changed it during setup).

### Accessing VNC in a VNC Viewer Client

1. Open your preferred VNC viewer and enter the following in the address field:

   ```
   localhost:5900
   ```

2. **Password**: Use the default password `123456` (or the one you set during setup).

---

## Running Example Scripts

To run example scripts within Jupyter Notebook or directly in the container:

1. Open a new terminal in Jupyter Notebook or a local terminal, then enter the container:

   ```bash
   ./exec.sh
   ```

2. Navigate to the examples directory:

   ```bash
   cd robotarium_python_simulator/rps/examples/plotting
   ```

3. Run the example script:

   ```bash
   python barrier_certificates_with_plotting.py
   ```

4. View the simulation output in the noVNC browser or your VNC viewer client.

---
