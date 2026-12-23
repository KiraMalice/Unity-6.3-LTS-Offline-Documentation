---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Memory.Experimental.ObjectFlagsExtensions.IsDontDestroyOnLoad.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Memory.Experimental.ObjectFlagsExtensions.IsDontDestroyOnLoad.html"
source_sha256: cfd6ea2bc65147c91985c94fddd818a2ed5dcba76cd000d642f26190805d2c8b
---

**Method group is Obsolete**

**Experimental**: this API is experimental and might be changed or removed in the future.

# [ObjectFlagsExtensions](Profiling.Memory.Experimental.ObjectFlagsExtensions.md).IsDontDestroyOnLoad

## Declaration

```csharp
Obsolete 


public static bool IsDontDestroyOnLoad(ObjectFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| flags | The ObjectFlags to compute from (accessible via this). |

### Returns

**bool**
Returns true if the object associated with this ObjectFlags is marked as DontDestroyOnLoad.

### Description

True if the object is marked as DontDestroyOnLoad; otherwise false.
