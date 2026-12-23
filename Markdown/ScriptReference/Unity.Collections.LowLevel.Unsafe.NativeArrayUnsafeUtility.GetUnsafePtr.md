---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.NativeArrayUnsafeUtility.GetUnsafePtr.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.NativeArrayUnsafeUtility.GetUnsafePtr.html"
source_sha256: 600613b1c69b8242f5a75afda5108e9cedd2b084b2387f7524d594e50bc562bd
---

# [NativeArrayUnsafeUtility](Unity.Collections.LowLevel.Unsafe.NativeArrayUnsafeUtility.md).GetUnsafePtr

## Declaration

```csharp
public static void* GetUnsafePtr(NativeArray<T> nativeArray);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nativeArray | The NativeArray to check. |

### Returns

**void\***
The memory buffer pointer of the NativeArray.

### Description

Gets the pointer to the memory buffer owner of a NativeArray, and checks whether there is write access to the NativeArray. If there is no write access to the NativeArray, an
InvalidOperationException is thrown.
