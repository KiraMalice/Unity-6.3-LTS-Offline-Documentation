---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/class-LightProbeProxyVolume-reference.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/class-LightProbeProxyVolume-reference.html"
source_sha256: 446c9c8fd3145c9ae32c323df327f34b38137f562c236ab7acc15c5b8737e05d
---

# Light Probe Proxy Volume component reference for the Built-In Render Pipeline

There are three options available:

| **Bounding Box Mode:** | **Function:** |
| --- | --- |
| **Automatic Local** (default value) | A local-space bounding box is computed. The interpolated Light Probe positions are generated inside this bounding box. If a Renderer component isn’t attached to the GameObject, then a default bounding box is generated. The bounding box computation encloses the current Renderer, and sets all the Renderers down the hierarchy that have the **Light Probes** property to **Use Proxy Volume**. |
| **Automatic World** | A bounding box is computed which encloses the current Renderer and all the Renderers down the hierarchy that have the **Light Probes** property set to **Use Proxy Volume**. The bounding box is world-aligned. |
| **Custom** | A custom bounding box is used. The bounding box is specified in the local-space of the GameObject. The bounding box editing tools are available. You can edit the bounding volume manually by modifying the **Size** and **Origin** values in the UI (see below). |
