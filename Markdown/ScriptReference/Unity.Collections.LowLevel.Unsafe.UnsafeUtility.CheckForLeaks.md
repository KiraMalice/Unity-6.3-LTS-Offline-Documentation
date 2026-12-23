---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.UnsafeUtility.CheckForLeaks.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.UnsafeUtility.CheckForLeaks.html"
source_sha256: b7789a2e41d5148c3d95ff9918ec5d57a9ff81e991ff83ae9b58a49835ef20c5
---

# [UnsafeUtility](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.md).CheckForLeaks

## Declaration

```csharp
public static int CheckForLeaks();
```

### Returns

**int**
The number of leaks found.

### Description

Gets a list of memory leaks.

Any memory allocated before this call that hasn't already been freed, is assumed to have leaked.
