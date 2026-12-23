---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ShadingRateCombiner.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ShadingRateCombiner.html"
source_sha256: e639b9eff733e6175af073d5b97a2a572785a63250c751c0508e8e9666c7c313
---

# ShadingRateCombiner

enumeration

## Declaration

```csharp

```

### Description

Constants that specify the shading rate combiner.

The various sources of shading rate are resolved using this model: C = A combiner B.  
  
Additional resources: [CommandBuffer.SetShadingRateCombiner](Rendering.CommandBuffer.SetShadingRateCombiner.md), [ShadingRateCombinerStage](Rendering.ShadingRateCombinerStage.md), [ShadingRateInfo.supportsPerImageTile](Rendering.ShadingRateInfo-supportsPerImageTile.md).

### Properties

| Property | Description |
| --- | --- |
| [Keep](Rendering.ShadingRateCombiner.Keep.md) | C = A |
| [Override](Rendering.ShadingRateCombiner.Override.md) | C = B |
| [Min](Rendering.ShadingRateCombiner.Min.md) | C = min(A, B) |
| [Max](Rendering.ShadingRateCombiner.Max.md) | C = max(A, B) |
