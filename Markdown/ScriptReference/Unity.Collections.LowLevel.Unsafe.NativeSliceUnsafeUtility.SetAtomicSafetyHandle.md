---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.NativeSliceUnsafeUtility.SetAtomicSafetyHandle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.NativeSliceUnsafeUtility.SetAtomicSafetyHandle.html"
source_sha256: 03d261b3b3cea0c75ff225f182df2c5b5ecce51e04634c69b94a67228a086e69
---

# [NativeSliceUnsafeUtility](Unity.Collections.LowLevel.Unsafe.NativeSliceUnsafeUtility.md).SetAtomicSafetyHandle

## Declaration

```csharp
public static void SetAtomicSafetyHandle(ref NativeSlice<T> slice,
Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle safety);
```

### Parameters

| Parameter | Description |
| --- | --- |
| slice | The NativeSlice to set. |
| safety | The AtomicSafetyHandle to use. |

### Description

Set the [AtomicSafetyHandle](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.md) on NativeSlice.
