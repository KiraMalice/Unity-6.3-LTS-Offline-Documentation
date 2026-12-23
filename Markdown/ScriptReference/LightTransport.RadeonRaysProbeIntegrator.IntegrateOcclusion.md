---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.RadeonRaysProbeIntegrator.IntegrateOcclusion.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.RadeonRaysProbeIntegrator.IntegrateOcclusion.html"
source_sha256: b242f75a2d290b1ab1debeb70a13a2b24c0faa84a233dd9fc2f4416b1a37d8af
---

# [RadeonRaysProbeIntegrator](LightTransport.RadeonRaysProbeIntegrator.md).IntegrateOcclusion

## Declaration

```csharp
public LightTransport.IProbeIntegrator.Result IntegrateOcclusion(LightTransport.IDeviceContext context,
int positionOffset,
int positionCount,
int sampleCount,
int maxLightsPerProbe,
BufferSlice<int> perProbeLightIndices,
BufferSlice<float> probeOcclusionEstimateOut);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | Device context. |
| positionOffset | Offset measured from the beginning of the probe position buffer. |
| positionCount | Number of probes to integrate. |
| sampleCount | Number of samples to take. |
| maxLightsPerProbe | Maximum number of lights per probe. The value must be 4. |
| perProbeLightIndices | Buffer slice containing the per probe light indices. |
| probeOcclusionEstimateOut | Buffer slice to write the probe occlusion estimate into. The size of the buffer in bytes should be maxLightsPerProbe \* sizeof(float). |

### Returns

**Result**
Return code.

### Description

Integrate occlusion.

The integrator does spherical sampling for each probe position. Occlusion is 1 if all rays hit front-facing triangles or the sky. Occlusion is 0 if all rays hit back-facing triangles.  
  
Additional resources: [InputExtraction.ComputeOcclusionLightIndicesFromBakeInput](LightTransport.InputExtraction.ComputeOcclusionLightIndicesFromBakeInput.md).
