---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.UnsafeUtility.FreeTracked.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.UnsafeUtility.FreeTracked.html"
source_sha256: acc64a9fe9d7210e43a295f4b2c63b43ade3a217fd9e5c4f75b0efb411684fdf
---

# [UnsafeUtility](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.md).FreeTracked

## Declaration

```csharp
public static void FreeTracked(void* memory,
Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| memory | Memory pointer. |
| allocator | Allocator. |

### Description

Free memory with leak tracking.

---

## Declaration

```csharp
public static void FreeTracked(void* memory,
Unity.Collections.MemoryLabel label);
```

### Parameters

| Parameter | Description |
| --- | --- |
| memory | Memory pointer. |
| label | The memory label that was used to allocate the memory. The memory label must match the one used during allocation to ensure correct deallocation. |

### Description

Free memory with leak tracking, using the specified memory label.
