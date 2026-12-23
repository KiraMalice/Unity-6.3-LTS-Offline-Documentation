---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo-hasHiddenSurfaceRemovalOnGPU.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo-hasHiddenSurfaceRemovalOnGPU.html"
source_sha256: 30ae3837ff09a7d59adecf92305852d0b51e404c47f3540d20126e0fd2687e64
---

# [SystemInfo](SystemInfo.md).hasHiddenSurfaceRemovalOnGPU

## Declaration

```csharp
public static bool hasHiddenSurfaceRemovalOnGPU;
```

### Description

True if the GPU supports hidden surface removal.

Some GPUs support hidden surface removal when rendering opaque objects. It is not necessary to do front-to-back sorting of opaque objects on the CPU for systems with such GPUs.  
  
 Additional resources: [Camera.opaqueSortMode](Camera-opaqueSortMode.md).
