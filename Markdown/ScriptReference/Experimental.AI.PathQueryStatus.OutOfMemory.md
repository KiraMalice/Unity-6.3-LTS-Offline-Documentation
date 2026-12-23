---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.AI.PathQueryStatus.OutOfMemory.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.AI.PathQueryStatus.OutOfMemory.html"
source_sha256: d87ee83a7a02fe76ed2465d159cd43e572eecc79e9f0efdf8ac044704c91c3be
---

**Method group is Obsolete**

**Experimental**: this API is experimental and might be changed or removed in the future.

# [PathQueryStatus](Experimental.AI.PathQueryStatus.md).OutOfMemory

## Declaration

```csharp
Obsolete
```

### Description

Operation ran out of memory.

**Known issue, will be fixed:** This flag is not currently reported when memory fails to be allocated because the Experimental.AI.NavMeshQuery is created with a `pathNodePoolSize` value too large. The NavMeshQuery will then be silently defective and might produce a crash.
