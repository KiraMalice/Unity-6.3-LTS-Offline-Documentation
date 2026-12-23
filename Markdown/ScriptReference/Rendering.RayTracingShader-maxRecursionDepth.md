---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingShader-maxRecursionDepth.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingShader-maxRecursionDepth.html"
source_sha256: c6b8bdfa8f9b5a6aa0a88716227336bb99d362a2ce57615a6d970636a5e70e94
---

# [RayTracingShader](Rendering.RayTracingShader.md).maxRecursionDepth

## Declaration

```csharp
public float maxRecursionDepth;
```

### Description

The maximum number of ray bounces this shader can trace (Read Only).

This value can be set in a .raytrace file using `#pragma max_recursion_depth` followed by a positive number.  
  
If you set `max_recursion_depth` value too low, your graphics device may go into removed state, and crash Unity.
To generate rays, your `max_recursion_depth` value must be at least 0. However, if you invoke the `TraceRay` HLSL function inside a closest hit shader (for example) your `max_recursion_depth` value must be at least 1.
