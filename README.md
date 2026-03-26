# Device Monitoring Project
![Workflow Diagram](img/detailedView.png)  

## Overview
This project aims to create a **centralized monitoring system** for a variety of devices across the organization, enabling teams to track performance, availability, and operational metrics in a unified way. The system is primarily targeted at the **RockFact team**, but is designed to be flexible and scalable for different device types.

As part of this project, a **Windows installer for Alloy** has been created to simplify deployment on machines that will be monitored. The installer is available under the [Releases] section. A Linux version of the installer is planned for future releases.

---

## Project Scope
- Monitor multiple device types, including Windows machines, Linux machines, and edge devices.
- Provide real-time metrics and logging to a **Grafana-based monitoring dashboard**.
- Enable easy deployment of Alloy and its configuration through the installer.
- Reference setup for **Siemens Edge devices** is provided using Docker Compose. The Docker Compose file demonstrates how the monitoring environment can be deployed on edge devices and serves as a template for future setups.

### Data Normalization (Unified Metrics)

One of the key design goals of this project is to **unify metrics across different platforms**.

Windows and Linux systems expose similar data using different metric names.  
Using Grafana Alloy, metrics are relabeled to a common naming scheme, for example:

- CPU → `cpu_time_total`
- Memory → `mem_available_bytes`, `mem_total_bytes`
- Disk → `fs_size_bytes`, `fs_free_bytes`

This ensures that dashboards and queries can be reused across platforms without modification.

---

## Example Workflow
The following diagram illustrates the high-level workflow of the monitoring system and how devices are integrated:

![Workflow Diagram](img/concept.png)  

Using Grafana Alloy, we are able to collect metrics and logs from a variety of sources, **including, but not limited to, the sources illustrated in the diagram above**.  
For a full list of datasources Alloy can gather information from, refer to Alloy's documentation: [Alloy Agent Components](http://grafana.com/docs/agent/latest/flow/reference/components/)

The architecture is based on:

Device → Alloy → Mimir → Grafana

- Alloy collects and transforms metrics  
- Mimir stores the time-series data  
- Grafana visualizes the data in dashboards
  
---

## Current Implementation

The following diagram illustrates what has been implemented so far. This is a high-level overview:

![Current Setup](img/setup.png)  

In Grafana, I have created two views.  
The first view you see when visiting the dashboard is the **Server Overview**:

For every Alloy instance sending metrics to Mimir, a row is added to the overview.  

I have created a **Status** column in the overview, which is based on CPU, RAM, and Disk usage:  

- If CPU, RAM, and Disk usage are **below 80%**, the status shows **OK**.

![Server Overview](img/overviewOK.png)

- If CPU, RAM, or Disk usage is **between 80-90%**, the status changes to **Warning**:  

![Overview Warning](img/overviewWarning.png)  

- If CPU, RAM, or Disk usage is **above 90%**, the status changes to **Critical**:  

![Overview Critical](img/overviewCritical.png)  

This provides a quick way to check whether all systems are operating normally.

The overview supports filtering by:
- Location  
- System type  
- Instance  

This allows users to quickly narrow down relevant systems without modifying queries.


Additional notes on metrics calculation:  
- CPU usage is calculated as the **average usage per core**.  
- In the Disk section, only the **most occupied disk** is displayed in the overview. If there are multiple disks in an instance, the **detailed view** reveals the rest.

---

The second view is the **Detailed View**, which provides more information about each system.  
A logging section will be added to the bottom in future updates:

![Detailed View](img/detailedView.png)

All metrics are collected in bytes and visualized in Grafana using binary units (GiB),  
to ensure consistency with operating system reporting.

---

## Installer
- The **Windows installer** simplifies Alloy installation and configuration.
- Automatically launches the Alloy Configurator and optionally the Advanced Configurator for detailed setup.
- Future plans:
  - Create a **Linux installer** with similar functionality.
  - Review and improve the workflow of the **Windows installer** to make it more stable and user-friendly.

---

## Future Plans
- Expand the monitoring system to additional device types and environments.
- Implement centralized logging and alerting across all monitored devices.
- Add checksum validation for installer downloads.
- Provide detailed documentation and setup guides for both Windows and Linux installations.

---

## Notes
- The Windows installer requires administrative privileges to run.
- Docker Compose examples are provided for reference and are **not part of the Windows installer**.
- This project is under active development; updates and improvements will be released periodically.

---

## Try it out
If you want to see it for yourself, just let me know, and i will create an account for you.
> Note: Access is restricted to the ROCKWOOL network (VPN or on-site).
