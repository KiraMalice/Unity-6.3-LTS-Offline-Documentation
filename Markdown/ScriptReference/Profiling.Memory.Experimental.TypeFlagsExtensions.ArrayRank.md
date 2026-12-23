---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Memory.Experimental.TypeFlagsExtensions.ArrayRank.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Memory.Experimental.TypeFlagsExtensions.ArrayRank.html"
source_sha256: 670c24aab17efc216c7e1b7b06cea39637cc32faed5ee914bbae2d753860a85a
---

**Method group is Obsolete**

**Experimental**: this API is experimental and might be changed or removed in the future.

# [TypeFlagsExtensions](Profiling.Memory.Experimental.TypeFlagsExtensions.md).ArrayRank

## Declaration

```csharp
Obsolete 


public static int ArrayRank(TypeFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| flags | The TypeFlags to compute the array rank of (assessible via this). |

### Returns

**int**
The array rank encoded in the Type Flags.

### Description

If the type is an array type, retrieves the array rank of the type flags.

For instance, a type of int[][] will return an array rank of 2.
