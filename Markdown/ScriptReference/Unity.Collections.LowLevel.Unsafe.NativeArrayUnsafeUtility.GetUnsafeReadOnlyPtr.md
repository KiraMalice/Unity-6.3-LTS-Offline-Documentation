---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.NativeArrayUnsafeUtility.GetUnsafeReadOnlyPtr.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.NativeArrayUnsafeUtility.GetUnsafeReadOnlyPtr.html"
source_sha256: 0a2b0f663d6151108d9eacc031249a89205c9d47192ca245cd544ae961c9f926
---

# [NativeArrayUnsafeUtility](Unity.Collections.LowLevel.Unsafe.NativeArrayUnsafeUtility.md).GetUnsafeReadOnlyPtr

## Declaration

```csharp
public static void* GetUnsafeReadOnlyPtr(NativeArray<T> nativeArray);
```

## Declaration

```csharp
public static void* GetUnsafeReadOnlyPtr(ReadOnly<T> nativeArray);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nativeArray | The NativeArray to check. |

### Returns

**void\***
The memory buffer pointer of the NativeArray.

### Description

Gets a pointer to the memory buffer of a NativeArray or NativeArray.ReadOnly.

When ENABLE\_UNITY\_COLLECTIONS\_CHECKS is set (which is always the case in the Editor, but never in a built player), this method
checks that the [AtomicSafetyHandle](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.md) associated with the NativeContainer can be read from and isn't written to from another thread. If it can't be read,
a System.InvalidOperationException is raised. While you can write to the returned pointer, this is generally unsafe. When this method call succeeds, you're
only guaranteed that reading from this pointer is safe. Writing to this pointer might lead to race conditions and crashes later during program execution.
