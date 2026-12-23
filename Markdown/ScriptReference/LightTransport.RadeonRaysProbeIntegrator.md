---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.RadeonRaysProbeIntegrator.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.RadeonRaysProbeIntegrator.html"
source_sha256: 2d15dbc04742ca53dcdba74f2aaf010e82dba60c9b583bc190acb2df67057a4c
---

# RadeonRaysProbeIntegrator

class in
UnityEngine.LightTransport

  

Implements interfaces:[IProbeIntegrator](LightTransport.IProbeIntegrator.md)

## Declaration

```csharp

```

### Description

RadeonRays-based light probe integrator.

This integrator implementation uses the [RadeonRaysContext](LightTransport.RadeonRaysContext.md) class, which implements the [IDeviceContext](LightTransport.IDeviceContext.md) interface. It uses the RadeonRays SDK for ray-triangle intersection testing and the OpenCL 1.2 API for compute.

### Constructors

| Constructor | Description |
| --- | --- |
| [RadeonRaysProbeIntegrator](LightTransport.RadeonRaysProbeIntegrator-ctor.md) | Constructor. |

### Public Methods

| Method | Description |
| --- | --- |
| [Dispose](LightTransport.RadeonRaysProbeIntegrator.Dispose.md) | Disposes the probe integrator. |
| [IntegrateDirectRadiance](LightTransport.RadeonRaysProbeIntegrator.IntegrateDirectRadiance.md) | Integrate direct radiance. |
| [IntegrateIndirectRadiance](LightTransport.RadeonRaysProbeIntegrator.IntegrateIndirectRadiance.md) | Integrate indirect radiance. |
| [IntegrateOcclusion](LightTransport.RadeonRaysProbeIntegrator.IntegrateOcclusion.md) | Integrate occlusion. |
| [IntegrateValidity](LightTransport.RadeonRaysProbeIntegrator.IntegrateValidity.md) | Integrate validity. |
| [Prepare](LightTransport.RadeonRaysProbeIntegrator.Prepare.md) | Prepare the integrator. |
| [SetProgressReporter](LightTransport.RadeonRaysProbeIntegrator.SetProgressReporter.md) | Set progress tracker. |
