---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingAABBsInstanceConfig-aabbCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingAABBsInstanceConfig-aabbCount.html"
source_sha256: a45498160e951800bea8093328d5372dea2ef2cc119568be02e5257bd16f84c9
---

# [RayTracingAABBsInstanceConfig](Rendering.RayTracingAABBsInstanceConfig.md).aabbCount

## Declaration

```csharp
public int aabbCount;
```

### Description

The number of AABBs Unity uses when you build the acceleration structure for this ray tracing instance.

Set the value to `-1` to add all the AABBs from [RayTracingAABBsInstanceConfig.aabbBuffer](Rendering.RayTracingAABBsInstanceConfig-aabbBuffer.md) to the acceleration structure.
