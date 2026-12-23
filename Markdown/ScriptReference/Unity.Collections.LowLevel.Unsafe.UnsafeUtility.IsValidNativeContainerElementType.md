---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.UnsafeUtility.IsValidNativeContainerElementType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.UnsafeUtility.IsValidNativeContainerElementType.html"
source_sha256: 5850b335d15ecc9748ca703494218fe94bc3c437a2b94c02857c5cfedc6c878a
---

# [UnsafeUtility](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.md).IsValidNativeContainerElementType

## Declaration

```csharp
public static bool IsValidNativeContainerElementType(Type type);
```

## Declaration

```csharp
public static bool IsValidNativeContainerElementType();
```

### Parameters

| Parameter | Description |
| --- | --- |
| type | The `System.Type` to check. |

### Returns

**bool**
True if type is acceptable as a native container element.

### Description

Checks whether the type is acceptable as an element type in a native container.
