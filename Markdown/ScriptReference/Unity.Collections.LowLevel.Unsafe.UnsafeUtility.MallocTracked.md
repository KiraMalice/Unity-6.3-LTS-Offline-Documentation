---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.UnsafeUtility.MallocTracked.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.UnsafeUtility.MallocTracked.html"
source_sha256: a6a2f521984ce8e80e5eeac04b511bcceecca0ea650faa97ee2a03c5bab9b7f3
---

# [UnsafeUtility](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.md).MallocTracked

## Declaration

```csharp
public static void* MallocTracked(long size,
int alignment,
Unity.Collections.Allocator allocator,
int callstacksToSkip);
```

### Parameters

| Parameter | Description |
| --- | --- |
| size | The size of the memory block to allocate, in bytes. Ensure the size is sufficient for the intended data storage to avoid buffer overflow. |
| alignment | Specifies the alignment of the memory block. Alignment must be a power of two to ensure efficient memory access patterns for various processor architectures. |
| allocator | The memory allocator used to manage the allocation. Choose an allocator type that matches the intended use case for the allocated memory, such as [Allocator.Temp](Unity.Collections.Allocator.Temp.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |
| callstacksToSkip | Specifies the number of call stack frames to skip when tracking memory. Adjust this to refine the granularity of stack traces collected for memory profiling. |

### Returns

**void\***
A pointer to the allocated memory block. Manage this pointer diligently, ensuring it is freed appropriately to prevent memory leaks and accessing invalid memory.

### Description

Allocates a block of memory with specified size, alignment, and tracking information.

The `MallocTracked` method allocates memory while providing options to track memory allocations for debugging and profiling purposes. This function is similar to [UnsafeUtility.Malloc](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.Malloc.md), but with additional tracking that helps identify memory allocations that might contribute to memory leaks or inefficiencies in performance-critical applications.  
  
Ensure that the allocated memory is properly freed with [UnsafeUtility.Free](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.Free.md) when it is no longer required to avoid memory leaks. Balance the `callstacksToSkip` parameter value to focus on your debugging needs while minimizing overhead.

```csharp
using System.Runtime.InteropServices;
using Unity.Collections;
using Unity.Collections.LowLevel.Unsafe;
using UnityEngine;

public class MallocTrackedSimplifiedExample : MonoBehaviour
{
    void Start()
    {
        // Enable Native Leak Detection with stack trace for debugging
        UnsafeUtility.SetLeakDetectionMode(NativeLeakDetectionMode.EnabledWithStackTrace);
        
        // Allocate a block of memory for a CustomNativeArray
        Allocate(10, Allocator.Persistent, out CustomNativeArray<int> array);

        // NOTE: Not freeing the buffer in this example; this is intentional for demonstration.
        // During a Domain reload, such as entering/exiting Play Mode, a warning will appear
        // if memory is not properly freed, aiding in identifying leaks.
    }

    [StructLayout(LayoutKind.Sequential)]
    unsafe struct CustomNativeArray<T> where T : struct
    {
        public void* m_Buffer;
        public int m_Length;
        public Allocator m_AllocatorLabel;
    }

    static void Allocate<T>(int length, Allocator allocator, out CustomNativeArray<T> array) where T : struct
    {
        long totalSize = UnsafeUtility.SizeOf<T>() * length;
        array = default;

        unsafe
        {
            // Allocate memory with leak detection tracking
            array.m_Buffer = UnsafeUtility.MallocTracked(totalSize, UnsafeUtility.AlignOf<T>(), allocator, 0);
        }

        // Set the array metadata
        array.m_Length = length;
        array.m_AllocatorLabel = allocator;
    }
}
```

See Also: [UnsafeUtility.FreeTracked](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.FreeTracked.md), [UnsafeUtility.Malloc](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.Malloc.md), [UnsafeUtility.SetLeakDetectionMode](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.SetLeakDetectionMode.md).

---

## Declaration

```csharp
public static void* MallocTracked(long size,
int alignment,
Unity.Collections.MemoryLabel label,
int callstacksToSkip);
```

### Parameters

| Parameter | Description |
| --- | --- |
| size | The size of the memory block to allocate, in bytes. Ensure the size is sufficient for the intended data storage to avoid buffer overflow. |
| alignment | Specifies the alignment of the memory block. Alignment must be a power of two to ensure efficient memory access patterns for various processor architectures. |
| label | The memory label to allocate under. |
| callstacksToSkip | Specifies the number of call stack frames to skip when tracking memory. Adjust this to refine the granularity of stack traces collected for memory profiling. |

### Returns

**void\***
A pointer to the allocated memory block. Manage this pointer carefully to prevent memory leaks and ensure proper deallocation.

### Description

Allocates a block of memory with specified size, alignment, memory label and tracking information.

The `MallocTracked` method allocates memory while providing options to track memory allocations for debugging and profiling purposes. This function is similar to [UnsafeUtility.Malloc](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.Malloc.md), but with additional tracking that helps identify memory allocations that might contribute to memory leaks or inefficiencies in performance-critical applications.  
  
Specifying a memory label helps in profiling and debugging memory usage in Unity.  
  
To avoid memory leaks, free the allocated memory with [UnsafeUtility.Free](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.Free.md) when it's no longer required. Balance the `callstacksToSkip` parameter value to focus on your debugging needs while minimizing overhead.

See Also: [MemoryLabel](Unity.Collections.MemoryLabel.md), [UnsafeUtility.FreeTracked](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.FreeTracked.md), [UnsafeUtility.Malloc](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.Malloc.md), [UnsafeUtility.SetLeakDetectionMode](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.SetLeakDetectionMode.md).
