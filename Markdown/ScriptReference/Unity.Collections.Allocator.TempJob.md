---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.Allocator.TempJob.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.Allocator.TempJob.html"
source_sha256: 3b89d029e7e25331bfc81744811307e7e37f90c24dbfc2c5b540eb0728b72927
---

# [Allocator](Unity.Collections.Allocator.md).TempJob

## Declaration

```csharp

```

### Description

Use a temporary job allocation.

A slower allocation than Temp but faster than Persistent. Use it for thread-safe allocations within a lifespan of four frames.   
  
**Important**: You must Dispose of this allocation type within four frames, or the console prints a warning, generated from the native code. Most small jobs use this
allocation type.
