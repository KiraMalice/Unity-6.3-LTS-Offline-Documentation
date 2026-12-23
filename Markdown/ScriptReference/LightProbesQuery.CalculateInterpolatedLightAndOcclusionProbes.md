---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightProbesQuery.CalculateInterpolatedLightAndOcclusionProbes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightProbesQuery.CalculateInterpolatedLightAndOcclusionProbes.html"
source_sha256: 9accd7102401b3376c88f9a4263c587cd0a35652ba36a95cc9e6443066df5612
---

# [LightProbesQuery](LightProbesQuery.md).CalculateInterpolatedLightAndOcclusionProbes

## Declaration

```csharp
public void CalculateInterpolatedLightAndOcclusionProbes(NativeArray<Vector3> positions,
NativeArray<int> tetrahedronIndices,
NativeArray<SphericalHarmonicsL2> lightProbes,
NativeArray<Vector4> occlusionProbes);
```

### Parameters

| Parameter | Description |
| --- | --- |
| positions | The array of world space positions used to evaluate the probes. |
| tetrahedronIndices | The array of tetrahedron indices that guide interpolation. Start with values of 0 and reuse results between frames for faster lookup. |
| lightProbes | The array of light probes where the resulting lighting is written to. |
| occlusionProbes | The array of occlusion probes where the resulting occlusion is written to. |

### Description

Calculate light probes and occlusion probes at the given world space positions.
