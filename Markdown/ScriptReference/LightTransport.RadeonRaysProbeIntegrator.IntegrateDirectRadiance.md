---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.RadeonRaysProbeIntegrator.IntegrateDirectRadiance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.RadeonRaysProbeIntegrator.IntegrateDirectRadiance.html"
source_sha256: 45582a2443c510ea50d8d88fc00bc196ffae737a3911c36c65be2b3cc582f990
---

# [RadeonRaysProbeIntegrator](LightTransport.RadeonRaysProbeIntegrator.md).IntegrateDirectRadiance(IDeviceContext,int,int,int,BufferSlice<SphericalHarmonicsL2>)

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
| ignoreEnvironment | Ignore environment lighting when computing direct contribution. |
| radianceEstimateOut | Buffer slice to write the radiance estimate into. |

### Returns

**void**
Return code.

### Description

Integrate direct radiance.

The integrator does spherical sampling of incoming direct radiance for each probe position.
