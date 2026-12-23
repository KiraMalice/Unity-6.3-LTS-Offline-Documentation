---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.Allocator.Temp.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.Allocator.Temp.html"
source_sha256: 6a0cbf82699e861dd4d05bf1423cdcc7f0b2d77a1f457e30327abc8e7eecee7e
---

# [Allocator](Unity.Collections.Allocator.md).Temp

## Declaration

```csharp

```

### Description

Use a temporary allocation.

The fastest allocation. Use it for allocations with a lifespan of one frame or fewer. You can't use Temp to pass allocations to NativeContainer
instances stored in a job's member field.
