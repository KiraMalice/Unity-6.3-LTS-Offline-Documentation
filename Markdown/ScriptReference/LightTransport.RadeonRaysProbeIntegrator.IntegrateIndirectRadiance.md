---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.RadeonRaysProbeIntegrator.IntegrateIndirectRadiance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.RadeonRaysProbeIntegrator.IntegrateIndirectRadiance.html"
source_sha256: 8ca22826ddb0bfefd62db9a93236667395a1c88ec04e6a07528eb3aac54d2c69
---

# [RadeonRaysProbeIntegrator](LightTransport.RadeonRaysProbeIntegrator.md).IntegrateIndirectRadiance(IDeviceContext,int,int,int,BufferSlice<SphericalHarmonicsL2>)

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| context | Device context. |
| positionOffset | Offset measured from the beginning of the probe position buffer. |
| positionCount | Number of probes to integrate. |
| sampleCount | Number of samples to take. |
| ignoreEnvironment | Ignore environment lighting when computing indirect contribution. |
| radianceEstimateOut | Buffer slice to write the radiance estimate into. |

### Returns

**void**
Return code.

### Description

Integrate indirect radiance.

The integrator does spherical sampling of incoming indirect radiance for each probe position.
