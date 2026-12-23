---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.NativeSliceUnsafeUtility.GetUnsafePtr.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.NativeSliceUnsafeUtility.GetUnsafePtr.html"
source_sha256: 17518472c90001800cf495214c554c9efa4981c2e0c2d21eb30c0120cbbaca64
---

# [NativeSliceUnsafeUtility](Unity.Collections.LowLevel.Unsafe.NativeSliceUnsafeUtility.md).GetUnsafePtr

## Declaration

```csharp
public static void* GetUnsafePtr(NativeSlice<T> nativeSlice);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nativeSlice | The NativeSlice to check. |

### Returns

**void\***
The memory buffer pointer of `nativeSlice`.

### Description

Gets a NativeSlice memory buffer pointer and checks whether the native array can be written to.
