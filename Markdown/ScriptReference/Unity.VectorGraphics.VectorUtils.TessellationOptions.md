---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.VectorGraphics.VectorUtils.TessellationOptions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.VectorGraphics.VectorUtils.TessellationOptions.html"
source_sha256: 14616f9ad914af8dde7d3e46fb6b89d4e4352f054f035e69dd8146f56abc0d63
---

# TessellationOptions

struct in
Unity.VectorGraphics

## Declaration

```csharp

```

### Description

Structure to store the tessellation options.

### Properties

| Property | Description |
| --- | --- |
| [MaxCordDeviation](Unity.VectorGraphics.VectorUtils.TessellationOptions.MaxCordDeviation.md) | The maximum distance on the cord to a straight line between to points after which more tessellation will be generated. To disable, specify float.MaxValue. |
| [MaxTanAngleDeviation](Unity.VectorGraphics.VectorUtils.TessellationOptions.MaxTanAngleDeviation.md) | The maximum angle (in degrees) between the curve tangent and the next point after which more tessellation will be generated. To disable, specify float.MaxValue. |
| [SamplingStepSize](Unity.VectorGraphics.VectorUtils.TessellationOptions.SamplingStepSize.md) | The number of samples used internally to evaluate the curves. More samples = higher quality. Should be between 0 and 1 (inclusive). |
| [StepDistance](Unity.VectorGraphics.VectorUtils.TessellationOptions.StepDistance.md) | The uniform tessellation step distance. |
