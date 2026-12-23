---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.UnsafeUtility.IsBlittable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.UnsafeUtility.IsBlittable.html"
source_sha256: 00ee0762a6c29d247f119f2b39f6ae0db17be2d5907f75528f1b946231b3dea3
---

# [UnsafeUtility](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.md).IsBlittable

## Declaration

```csharp
public static bool IsBlittable();
```

## Declaration

```csharp
public static bool IsBlittable(Type type);
```

### Parameters

| Parameter | Description |
| --- | --- |
| type | The `System.Type` of a struct. |

### Returns

**bool**
True if struct is blittable, otherwise false.

### Description

Gets whether a struct is blittable.
