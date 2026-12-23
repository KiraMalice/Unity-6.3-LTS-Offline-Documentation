---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.UnsafeUtility.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.UnsafeUtility.html"
source_sha256: 7b1af1d8f2cf9c5bfd12764487010cb7c080e72eb514c8bfb3ef48a59f681840
---

# UnsafeUtility

class in
Unity.Collections.LowLevel.Unsafe

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Provides a collection of low-level, unsafe utility methods for memory operations in Unity.

The `UnsafeUtility` class provides functions for direct memory manipulation. These functions are unsafe because they allow you to bypass the safety restrictions of managed code. You can perform operations such as memory allocation, deallocation, copying, and setting memory directly.  
  
Use these methods with extreme caution to avoid memory leaks, access violations, or data corruption. The `UnsafeUtility` class is intended for scenarios where performance is critical, and the overhead of managed memory safety is prohibitive.  
  
Common use cases include interaction with native code, performance-critical sections in custom collections or game systems, and low-level manipulation required by specific algorithms.

```csharp
using Unity.Collections;
using Unity.Collections.LowLevel.Unsafe;
using UnityEngine;

public class UnsafeUtilityExample : MonoBehaviour
{
    void Start()
    {
        unsafe
        {
            // Allocate a block of unmanaged memory to store 10 integers
            int sizeOfInt = UnsafeUtility.SizeOf<int>();
            int length = 10;
            void* memoryBlock = UnsafeUtility.Malloc(sizeOfInt * length, 4, Allocator.Temp);

            // Write data to the allocated memory
            for (int i = 0; i < length; i++)
            {
                UnsafeUtility.WriteArrayElement<int>(memoryBlock, i, i * 10);
            }

            // Read and print data from the allocated memory
            for (int i = 0; i < length; i++)
            {
                int value = UnsafeUtility.ReadArrayElement<int>(memoryBlock, i);
                Debug.Log("Value: " + value);
            }

            // Free the allocated unmanaged memory
            UnsafeUtility.Free(memoryBlock, Allocator.Temp);
        }
    }
}
```

Additional resources: [NativeArray<T0>](Unity.Collections.NativeArray_1.md), [NativeArrayUnsafeUtility](Unity.Collections.LowLevel.Unsafe.NativeArrayUnsafeUtility.md), [Job system overview](../Manual/job-system.md).

### Static Methods

| Method | Description |
| --- | --- |
| [AddressOf](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.AddressOf.md) | Obtains the memory address of the specified object as a pointer. |
| [AlignOf](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.AlignOf.md) | Retrieves the minimum memory alignment requirement for a specified struct type. |
| [ArrayElementAsRef](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.ArrayElementAsRef.md) | Obtains a reference to a value of type T in an array at a specified index in memory. |
| [As](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.As.md) | Performs an unsafe cast of a specified object to a different type. |
| [AsRef](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.AsRef.md) | Gets a reference to a struct at a specific memory location. |
| [CheckForLeaks](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.CheckForLeaks.md) | Gets a list of memory leaks. |
| [CopyObjectAddressToPtr](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.CopyObjectAddressToPtr.md) | Assigns an object reference to a struct or pinned class. |
| [CopyPtrToStructure](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.CopyPtrToStructure.md) | Copies sizeof(T) bytes from a memory pointer to a struct. |
| [CopyStructureToPtr](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.CopyStructureToPtr.md) | Copies sizeof(T) bytes from a memory pointer to a struct. |
| [EnumEquals](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.EnumEquals.md) | Determines whether specified enums are equal without boxing. |
| [EnumToInt](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.EnumToInt.md) | Gets the integer representation of an enum value without boxing. |
| [ForgiveLeaks](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.ForgiveLeaks.md) | Tells the leak checking system to ignore any memory allocations made up to that point. |
| [Free](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.Free.md) | Frees a block of memory that was previously allocated. |
| [FreeTracked](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.FreeTracked.md) | Free memory with leak tracking. |
| [GetFieldOffset](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.GetFieldOffset.md) | Returns the offset of the field relative struct or class it is contained in. |
| [GetLeakDetectionMode](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.GetLeakDetectionMode.md) | Gets the mode of memory leak detection. |
| [IsBlittable](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.IsBlittable.md) | Gets whether a struct is blittable. |
| [IsNativeContainerType](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.IsNativeContainerType.md) | Checks whether a struct or type is a NativeContainer. |
| [IsUnmanaged](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.IsUnmanaged.md) | Checks whether the struct or type is unmanaged. |
| [IsValidAllocator](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.IsValidAllocator.md) | Returns true if the allocator label is valid and can be used to allocate or deallocate memory. |
| [IsValidNativeContainerElementType](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.IsValidNativeContainerElementType.md) | Checks whether the type is acceptable as an element type in a native container. |
| [Malloc](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.Malloc.md) | Allocates a block of memory of a specified size and alignment. |
| [MallocTracked](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.MallocTracked.md) | Allocates a block of memory with specified size, alignment, and tracking information. |
| [MemClear](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.MemClear.md) | Clears a block of memory, setting all bytes to zero. |
| [MemCmp](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.MemCmp.md) | Checks whether two memory regions are identical. |
| [MemCpy](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.MemCpy.md) | Copies a specified number of bytes from a source memory location to a destination memory location. |
| [MemCpyReplicate](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.MemCpyReplicate.md) | Copies memory from a source to a destination and replicates it multiple times. |
| [MemCpyStride](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.MemCpyStride.md) | Copies data between memory blocks with specified strides, allowing skipped bytes in both source and destination. |
| [MemMove](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.MemMove.md) | Copies a specified number of bytes from a source memory location to a destination, allowing overlapping regions. |
| [MemSet](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.MemSet.md) | Sets a block of memory to a specified byte value for a defined size. |
| [MemSwap](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.MemSwap.md) | Swap the content of two memory buffers of the same size. |
| [PinGCArrayAndGetDataAddress](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.PinGCArrayAndGetDataAddress.md) | Pins a garbage-collected (GC) array and returns the address of its first element, ensuring the array's memory location remains fixed. |
| [PinGCObjectAndGetAddress](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.PinGCObjectAndGetAddress.md) | Pins an object in memory, ensuring it remains at a fixed memory location during garbage collection. |
| [ReadArrayElement](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.ReadArrayElement.md) | Read array element. |
| [ReadArrayElementWithStride](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.ReadArrayElementWithStride.md) | Read array element with stride. |
| [ReleaseGCObject](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.ReleaseGCObject.md) | Releases a GC handle obtained from UnsafeUtility.PinGCObjectAndGetAddress or UnsafeUtility.PinGCArrayAndGetDataAddress. |
| [SetLeakDetectionMode](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.SetLeakDetectionMode.md) | Set the leak detection mode. |
| [SizeOf](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.SizeOf.md) | Determines the size, in bytes, of a specified type, including padding for alignment. |
| [WriteArrayElement](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.WriteArrayElement.md) | Write array element. |
| [WriteArrayElementWithStride](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.WriteArrayElementWithStride.md) | Write array element with stride. |
