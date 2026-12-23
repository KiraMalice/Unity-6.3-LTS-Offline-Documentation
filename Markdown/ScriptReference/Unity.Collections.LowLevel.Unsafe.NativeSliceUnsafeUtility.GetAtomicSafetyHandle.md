---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.NativeSliceUnsafeUtility.GetAtomicSafetyHandle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.NativeSliceUnsafeUtility.GetAtomicSafetyHandle.html"
source_sha256: f523a28b12afabde775899adbf0ff604c52dfee71f83fc880b785af13b240f80
---

# [NativeSliceUnsafeUtility](Unity.Collections.LowLevel.Unsafe.NativeSliceUnsafeUtility.md).GetAtomicSafetyHandle

## Declaration

```csharp
public static Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle GetAtomicSafetyHandle(NativeSlice<T> slice);
```

### Parameters

| Parameter | Description |
| --- | --- |
| slice | The NativeSlice to check. |

### Returns

**AtomicSafetyHandle**
The [AtomicSafetyHandle](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.md) of `slice`.

### Description

Gets the [AtomicSafetyHandle](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.md) for a NativeSlice.
