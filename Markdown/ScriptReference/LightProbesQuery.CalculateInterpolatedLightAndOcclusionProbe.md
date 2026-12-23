---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightProbesQuery.CalculateInterpolatedLightAndOcclusionProbe.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightProbesQuery.CalculateInterpolatedLightAndOcclusionProbe.html"
source_sha256: fbec714eb4b0228df5cf8de90ca25a20068b322542d2bfe8469c28c649aff0c2
---

# [LightProbesQuery](LightProbesQuery.md).CalculateInterpolatedLightAndOcclusionProbe

## Declaration

```csharp
public void CalculateInterpolatedLightAndOcclusionProbe(Vector3 position,
ref int tetrahedronIndex,
out Rendering.SphericalHarmonicsL2 lightProbe,
out Vector4 occlusionProbe);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The world space position used to evaluate the probe. |
| tetrahedronIndex | Tetrahedron index that guides interpolation. Start with a value of 0 and reuse results between frames for faster lookup. |
| lightProbe | The light probe where the resulting lighting is written to. |
| occlusionProbe | The occlusion probe where the resulting occlusion is written to. |

### Description

Calculate light probe and occlusion probe at the given world space position.
