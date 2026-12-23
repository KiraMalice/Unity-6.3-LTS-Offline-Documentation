---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingAccelerationStructure.BuildSettings-relativeOrigin.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingAccelerationStructure.BuildSettings-relativeOrigin.html"
source_sha256: 6a292ac59a6fc5e21da0e498f62975b993c4f1a5c28d7637bc9ed877bdb0e489
---

# [RayTracingAccelerationStructure.BuildSettings](Rendering.RayTracingAccelerationStructure.BuildSettings.md).relativeOrigin

## Declaration

```csharp
public Vector3 relativeOrigin;
```

### Description

The relative origin of ray tracing instances.

This value is subtracted from the original instance position to get the final instance position. If you do camera-relative ray tracing, you can use `relativeOrigin` to get more accurate ray-geometry intersection results.
