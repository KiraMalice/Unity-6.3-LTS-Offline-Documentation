---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CullingResults.FillLightAndReflectionProbeIndices.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CullingResults.FillLightAndReflectionProbeIndices.html"
source_sha256: 9ec3d4a4127ece505247d6a2ef8ad9d427e9677d8ce3ef0ed1a99d74ecf275e9
---

# [CullingResults](Rendering.CullingResults.md).FillLightAndReflectionProbeIndices

## Declaration

```csharp
public void FillLightAndReflectionProbeIndices(ComputeBuffer computeBuffer);
```

## Declaration

```csharp
public void FillLightAndReflectionProbeIndices(GraphicsBuffer buffer);
```

### Parameters

| Parameter | Description |
| --- | --- |
| computeBuffer | The compute buffer object to fill. |
| buffer | The buffer object to fill. |

### Description

Fills a buffer with per-object light indices.

Additional resources: [CullingResults.lightIndexCount](Rendering.CullingResults-lightIndexCount.md), [CullingResults.visibleLights](Rendering.CullingResults-visibleLights.md), [CullingResults.visibleReflectionProbes](Rendering.CullingResults-visibleReflectionProbes.md).
