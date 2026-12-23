---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Memory.Experimental.TypeFlagsExtensions.IsValueType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Memory.Experimental.TypeFlagsExtensions.IsValueType.html"
source_sha256: e36bc23206fc2865118efc8e472fb65c3a8438896c1b0bf7526f487e3ff5a1b5
---

**Method group is Obsolete**

**Experimental**: this API is experimental and might be changed or removed in the future.

# [TypeFlagsExtensions](Profiling.Memory.Experimental.TypeFlagsExtensions.md).IsValueType

## Declaration

```csharp
Obsolete 


public static bool IsValueType(TypeFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| flags | The TypeFlags to compute from (accessible via this). |

### Returns

**bool**
Returns true if the type associated with this TypeFlags is a value type (as opposed to a reference type).

### Description

Returns whether the type describes a value type.
