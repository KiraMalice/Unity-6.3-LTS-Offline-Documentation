---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.RadeonRaysWorld.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.RadeonRaysWorld.html"
source_sha256: 5f088d02273e30648826c7de74324b0d3dda4cbd44ca9ff0731ea90b932080f5
---

# RadeonRaysWorld

class in
UnityEngine.LightTransport

  

Implements interfaces:[IWorld](LightTransport.IWorld.md)

## Declaration

```csharp

```

### Description

RadeonRays integration world.

This is an abstration for the different world space structures used by the integrator. This could be acceleration structures, lookup tables and other data structures that can be shared between integrators.

### Constructors

| Constructor | Description |
| --- | --- |
| [RadeonRaysWorld](LightTransport.RadeonRaysWorld-ctor.md) | Create a new RadeonRaysWorld. This class uses a version of RadeonRays SDK based on OpenCL 1.2. |

### Public Methods

| Method | Description |
| --- | --- |
| [Dispose](LightTransport.RadeonRaysWorld.Dispose.md) | Disposes the RadeonRaysWorld. |
| [GetIntegrationContext](LightTransport.RadeonRaysWorld.GetIntegrationContext.md) | Get the Integration context. |
| [SetIntegrationContext](LightTransport.RadeonRaysWorld.SetIntegrationContext.md) | Set integration context. |
