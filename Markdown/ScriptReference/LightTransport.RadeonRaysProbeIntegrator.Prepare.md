---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.RadeonRaysProbeIntegrator.Prepare.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.RadeonRaysProbeIntegrator.Prepare.html"
source_sha256: 4fcd98efe3ab115d1e3f8b954c3872c24caca46866572551645cf17e1bf3f54a
---

# [RadeonRaysProbeIntegrator](LightTransport.RadeonRaysProbeIntegrator.md).Prepare

## Declaration

```csharp
public void Prepare(LightTransport.IDeviceContext context,
LightTransport.IWorld world,
BufferSlice<Vector3> positions,
float pushoff,
int bounceCount);
```

### Parameters

| Parameter | Description |
| --- | --- |
| world | World. |
| positions | BufferSlice containing the probe positions to integrate. |
| pushoff | The offset to add to the rays traced from each probe position. You can use this parameter to prevent self-intersections when 32 bit floating point precision is an issue, for instance when integrating a large open world. |
| bounceCount | Number of light bounces. |
| context | Device context. |

### Description

Prepare the integrator.

The preparation can take a significant time if the world is large or OpenCL kernels haven't been written to cache yet.
