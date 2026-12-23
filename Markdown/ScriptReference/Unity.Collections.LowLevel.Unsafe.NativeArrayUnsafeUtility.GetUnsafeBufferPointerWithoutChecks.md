---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.NativeArrayUnsafeUtility.GetUnsafeBufferPointerWithoutChecks.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.NativeArrayUnsafeUtility.GetUnsafeBufferPointerWithoutChecks.html"
source_sha256: 3f903590ffadab8187e0ad956dd91cc326a4236351c6067e15e44b22ccd7706a
---

# [NativeArrayUnsafeUtility](Unity.Collections.LowLevel.Unsafe.NativeArrayUnsafeUtility.md).GetUnsafeBufferPointerWithoutChecks

## Declaration

```csharp
public static void* GetUnsafeBufferPointerWithoutChecks(NativeArray<T> nativeArray);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nativeArray | The NativeArray to check. |

### Returns

**void\***
The memory buffer pointer of the NativeArray.

### Description

Gets the pointer to the data owner of a NativeArray, without performing checks.
