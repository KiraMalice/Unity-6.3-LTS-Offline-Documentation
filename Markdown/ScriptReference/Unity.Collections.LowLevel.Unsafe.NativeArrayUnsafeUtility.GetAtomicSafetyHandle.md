---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.NativeArrayUnsafeUtility.GetAtomicSafetyHandle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.NativeArrayUnsafeUtility.GetAtomicSafetyHandle.html"
source_sha256: 9c735ad00c25fa89d2acde73aa07577ad0e0df886b6dc36dc7f924beca21c00f
---

# [NativeArrayUnsafeUtility](Unity.Collections.LowLevel.Unsafe.NativeArrayUnsafeUtility.md).GetAtomicSafetyHandle

## Declaration

```csharp
public static Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle GetAtomicSafetyHandle(NativeArray<T> array);
```

### Parameters

| Parameter | Description |
| --- | --- |
| array | The NativeArray to check. |

### Returns

**AtomicSafetyHandle**
The [AtomicSafetyHandle](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.md) of the given NativeArray.

### Description

Gets the [AtomicSafetyHandle](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.md) that is used for safety control on a NativeArray.
