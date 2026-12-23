---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.NativeSliceUnsafeUtility.GetUnsafeReadOnlyPtr.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.NativeSliceUnsafeUtility.GetUnsafeReadOnlyPtr.html"
source_sha256: e100613c1c421f862ea19e861504497d8d13c0eab2d998e4f0c022729eb627e8
---

# [NativeSliceUnsafeUtility](Unity.Collections.LowLevel.Unsafe.NativeSliceUnsafeUtility.md).GetUnsafeReadOnlyPtr

## Declaration

```csharp
public static void* GetUnsafeReadOnlyPtr(NativeSlice<T> nativeSlice);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nativeSlice | The NativeSlice to check. |

### Returns

**void\***
The memory buffer pointer of `nativeSlice`.

### Description

Gets a NativeSlice memory buffer pointer and checks whether the native array can be read from.
