---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.Allocator.Domain.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.Allocator.Domain.html"
source_sha256: fd3702af6371b4ea368ad1c6199a31bef2b6935c6031803a65ac6601de0d92c0
---

# [Allocator](Unity.Collections.Allocator.md).Domain

## Declaration

```csharp

```

### Description

Use an allocation associated with the lifetime of a domain.

You don't need to free this memory, because Unity frees it automatically at domain unload. However, to conserve memory,
you can free it at any time. Freeing a large number of such allocations in one frame, such that the array of freed pointers is larger than L2 cache,
might exhibit a measurable loss of performance.  
  
**Note**: The Domain allocator can track a maximum of 262144 (256 \* 1024) individual allocations. If the number of allocations exceeds that number, Unity logs an error and does not free excessive allocations automatically.
