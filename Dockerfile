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

# Create the user and set bash as the default shell
RUN groupadd --gid $USER_GID $USERNAME \
    && useradd --uid $USER_UID --gid $USER_GID -m $USERNAME \
    && usermod --shell /bin/bash $USERNAME \
    && apt-get update \
    && apt-get install -y sudo \
    && echo $USERNAME ALL=\(root\) NOPASSWD:ALL > /etc/sudoers.d/$USERNAME \
    && chmod 0440 /etc/sudoers.d/$USERNAME

RUN apt-get install passwd -y    
RUN apt-get install openssh-server -y

# Create the SSH privilege separation directory
RUN mkdir -p /run/sshd

RUN echo $USERNAME:$USERNAME | chpasswd
EXPOSE 22


RUN pip3 install scipy numpy matplotlib cvxopt jupyterlab ipykernel pandas unstructured reportlab pyyaml seaborn
RUN pip3 install shapely
RUN pip install Flask Flask-SQLAlchemy


RUN git clone https://github.com/atif275/robotarium_python_simulator.git
WORKDIR /code/robotarium_python_simulator
RUN pip3 install .

WORKDIR /code/
ENV DISPLAY=:0

# Final CMD instruction to run SSH daemon in the foreground
CMD ["/usr/sbin/sshd", "-D"]

