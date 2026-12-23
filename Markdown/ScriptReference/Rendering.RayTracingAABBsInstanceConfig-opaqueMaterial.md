---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingAABBsInstanceConfig-opaqueMaterial.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingAABBsInstanceConfig-opaqueMaterial.html"
source_sha256: 0f975099541b4dde7c36ce586cbdc4279f44226559279a14ed63f8a01dd39538
---

# [RayTracingAABBsInstanceConfig](Rendering.RayTracingAABBsInstanceConfig.md).opaqueMaterial

## Declaration

```csharp
public bool opaqueMaterial;
```

### Description

Determines whether Unity considers the material opaque.

If you use ray tracing shaders, Unity disables any hit shaders for opaque materials so the GPU doesn't execute them.
