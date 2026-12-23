---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.UnsafeUtility.IsUnmanaged.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.UnsafeUtility.IsUnmanaged.html"
source_sha256: ac289339688f43dbf2d91bcaf785dd30bdba6d747c6221b4bd0ee521a6e9806d
---

# [UnsafeUtility](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.md).IsUnmanaged

## Declaration

```csharp
public static bool IsUnmanaged();
```

## Declaration

```csharp
public static bool IsUnmanaged(Type type);
```

### Parameters

| Parameter | Description |
| --- | --- |
| type | The `System.Type` of a struct. |

### Returns

**bool**
True if `type` is unmanaged, otherwise false.

### Description

Checks whether the struct or type is unmanaged.

An unmanaged type contains no managed fields, and can be freely copied in memory.
