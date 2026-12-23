---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.UnsafeUtility.ForgiveLeaks.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.UnsafeUtility.ForgiveLeaks.html"
source_sha256: 91040b9dd21d409e4cee166d13994f2d968fa0ecaec0a211c32a5420f8fe605f
---

# [UnsafeUtility](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.md).ForgiveLeaks

## Declaration

```csharp
public static int ForgiveLeaks();
```

### Returns

**int**
The number of leaks forgiven.

### Description

Tells the leak checking system to ignore any memory allocations made up to that point.
