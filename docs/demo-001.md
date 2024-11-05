# Demo 1 Outline: UAV Delivery to Huntsville High School

#### Universe Definition
- **Bounding Box**:
  - Northern Boundary: 34.72497
  - Southern Boundary: 34.69792
  - Eastern Boundary: -86.57522
  - Western Boundary: -86.60798

#### Objective
- Simulate a UAV delivery of an EpiPen from **Huntsville Hospital** to **Huntsville High School** using a modified Robotarium environment.

---

### Steps to Implement

#### Step 1: Background Setup
1. **Street Map Download**
   - Source: OpenStreetMap (OSM)
   - **Action**: Download a detailed street map within the specified bounding box and integrate it as a background image for the modified Robotarium environment.

#### Step 2: Landmark Identification
1. **Key Locations from OSM**: Import and overlay approximate outlines for:
   - **Huntsville High School**: 
     - Coordinates: (34.714829488080866, -86.58320972989107)
   - **Huntsville Fire Department Station 6** (initial location for the drone):
     - Coordinates: (34.70154406480775, -86.60247596057708)
   - **Hospitals (Delivery Source)**
     - **Huntsville Hospital**: (34.72134125895513, -86.58072651639795)
     - **Huntsville Hospital Medical Mall**: (34.72152548116266, -86.59182299311212)

#### Step 3: Drone Flight Simulation
1. **Route**: Define and visualize the path from **Huntsville Hospital** to **Huntsville High School**.
2. **Movement**: Code the robot to follow a flight path that simulates a direct delivery trajectory between the specified start and endpoint.

#### Step 4: Drone Visualization
1. **Robot Modification**: Adjust Robotarium’s robot model to visually resemble a drone:
   - Add drone-like features (e.g., propellers or outline adjustments).
   - Implement minimal but distinguishable visual changes to represent the UAV in the simulation.

---

This organization ensures a focused approach to prepare Demo 1 effectively with the essential modifications.