---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.NativeArrayUnsafeUtility.ConvertExistingDataToNativeArray.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.NativeArrayUnsafeUtility.ConvertExistingDataToNativeArray.html"
source_sha256: f8d0112a543fc389e6ecb86b72f80a01598cf93237e47cb5cb6b1155022cfaa0
---

# [NativeArrayUnsafeUtility](Unity.Collections.LowLevel.Unsafe.NativeArrayUnsafeUtility.md).ConvertExistingDataToNativeArray

## Declaration

```csharp
public static NativeArray<T> ConvertExistingDataToNativeArray(void* dataPointer,
int length,
Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| dataPointer | Pointer to the preallocated data. |
| length | Number of elements. The length of the data in bytes is computed automatically from this. |
| allocator | The [Allocator](Unity.Collections.Allocator.md) type to use. |

### Returns

**NativeArray<T>**
A new NativeArray, allocated with the given `allocator` strategy and wrapping the provided data.

### Description

Converts a buffer to a NativeArray.

You can use this method to turn an existing buffer into a NativeArray. Ownership of the data is controlled via the allocation
strategy that the allocator argument provides. Use [Allocator.None](Unity.Collections.Allocator.None.md) if the data is owned externally, and the other arguments to transfer control to the
NativeArray.

---

## Declaration

```csharp
public static NativeArray<T> ConvertExistingDataToNativeArray(Span<T> data,
Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| data | Span of the preallocated data. |
| allocator | The [Allocator](Unity.Collections.Allocator.md)] type to use. |

### Returns

**NativeArray<T>**
A new NativeArray, allocated with the given `allocator` strategy and wrapping the provided data.

### Description

Converts a buffer to a NativeArray.

You can use this method to turn an existing buffer into a NativeArray. Ownership of the data is controlled via the allocation
strategy that the allocator argument provides. Use [Allocator.None](Unity.Collections.Allocator.None.md) if the data is owned externally, and the other arguments to transfer control to the
NativeArray.
