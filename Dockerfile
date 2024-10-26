# Use Debian as the base image
FROM python:3.10 AS flatlandbx

# Install required packages
RUN apt-get update && \
    apt-get install -y \
    x11vnc xvfb fluxbox xterm wget supervisor \
    firefox-esr \
    net-tools sudo && \
    apt-get clean

RUN apt install x11-apps vim -y

RUN pip install websockify

# Install noVNC (for web-based VNC access)
RUN mkdir -p /opt/novnc/utils/websockify && \
   wget -qO- https://github.com/novnc/noVNC/archive/v1.2.0.tar.gz | tar xz --strip-components=1 -C /opt/novnc && \
   wget -qO- https://github.com/novnc/websockify/archive/v0.9.0.tar.gz | tar xz --strip-components=1 -C /opt/novnc/utils/websockify

# Create necessary directories
RUN mkdir -p /var/run/xvfb /root/.vnc

# Set up the VNC password
RUN x11vnc -storepasswd 123456 /root/.vnc/passwd

# Expose VNC and noVNC ports
EXPOSE 5900-6000 18080-18180

EXPOSE 10101
WORKDIR /code

ARG USERNAME=user
ARG USER_UID=1000
ARG USER_GID=$USER_UID

# Create the user
RUN groupadd --gid $USER_GID $USERNAME \
    && useradd --uid $USER_UID --gid $USER_GID -m $USERNAME \
    #
    # [Optional] Add sudo support. Omit if you don't need to install software after connecting.
    && apt-get update \
    && apt-get install -y sudo \
    && echo $USERNAME ALL=\(root\) NOPASSWD:ALL > /etc/sudoers.d/$USERNAME \
    && chmod 0440 /etc/sudoers.d/$USERNAME


RUN pip3 install scipy
RUN pip3 install numpy
RUN pip3 install matplotlib
RUN pip3 install cvxopt

RUN git clone https://github.com/robotarium/robotarium_python_simulator.git
WORKDIR /code/robotarium_python_simulator
RUN pip3 install .

RUN pip3 install jupyterlab
RUN pip3 install ipykernel
RUN pip3 install pandas
RUN pip3 install unstructured
RUN pip3 install reportlab
RUN pip3 install pyyaml
RUN pip3 install seaborn

# ********************************************************
# * Anything else you want to do like clean up goes here *
# ********************************************************

# [Optional] Set the default user. Omit if you want to keep the default as root.
USER $USERNAME

WORKDIR /code/

ENTRYPOINT [ "jupyter", "lab", "--ip=0.0.0.0", "--port=10101" ]

