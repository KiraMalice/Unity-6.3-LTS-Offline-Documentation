---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.RadeonRaysProbeIntegrator.IntegrateValidity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.RadeonRaysProbeIntegrator.IntegrateValidity.html"
source_sha256: 9d6a1942592694d970ed2acc2ac10730645a4daae78fdded613ea7d1df54bff7
---

# [RadeonRaysProbeIntegrator](LightTransport.RadeonRaysProbeIntegrator.md).IntegrateValidity

## Declaration

```csharp
public LightTransport.IProbeIntegrator.Result IntegrateValidity(LightTransport.IDeviceContext context,
int positionOffset,
int positionCount,
int sampleCount,
BufferSlice<float> validityEstimateOut);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | Device context. |
| positionOffset | Offset measured from the beginning of the probe position buffer. |
| positionCount | Number of probes to integrate. |
| sampleCount | Number of samples to take. |
| validityEstimateOut | Buffer slice to write the validity estimate into. |

### Returns

**Result**
Return code.

### Description

Integrate validity.

The integrator does spherical sampling for each probe position. Validity is 1 if all rays hit front-facing triangles or the sky. Validity is 0 if all rays hit back-facing triangles.
