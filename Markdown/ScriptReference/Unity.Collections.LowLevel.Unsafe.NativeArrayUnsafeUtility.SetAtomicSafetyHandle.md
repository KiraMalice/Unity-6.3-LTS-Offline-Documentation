---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.NativeArrayUnsafeUtility.SetAtomicSafetyHandle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.NativeArrayUnsafeUtility.SetAtomicSafetyHandle.html"
source_sha256: cfe9cee23245227bfeb286a562686be9daaa3637e0fdcd0fe19c213422836645
---

# [NativeArrayUnsafeUtility](Unity.Collections.LowLevel.Unsafe.NativeArrayUnsafeUtility.md).SetAtomicSafetyHandle

## Declaration

```csharp
public static void SetAtomicSafetyHandle(ref NativeArray<T> array,
Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle safety);
```

### Parameters

| Parameter | Description |
| --- | --- |
| array | The NativeArray to set a new handle on. |
| safety | The new AtomicSafetyHandle to set. |

### Description

Sets a new [AtomicSafetyHandle](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.md) on a NativeArray.
