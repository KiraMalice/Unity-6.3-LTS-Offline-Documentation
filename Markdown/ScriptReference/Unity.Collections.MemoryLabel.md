---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.MemoryLabel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.MemoryLabel.html"
source_sha256: b4ff356c5ef7b1bdbf5a8eb52430ebb0eb055924cd64466b8984323517b32553
---

# MemoryLabel

struct in
Unity.Collections

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Represents a memory label used for profiling and tracking memory allocations in Unity.

Memory labels are useful when you want to group allocations for specific objects or systems. They can help in debugging memory issues and understanding the memory footprint of your application.  
  
 When you create a [NativeArray<T0>](Unity.Collections.NativeArray_1.md) or [UnsafeUtility.Malloc](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.Malloc.md), you can specify a memory label to associate with that allocation.  
  
 Memory labels can only be used with allocators that support memory labeling, i.e. [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md) and [Allocator.Domain](Unity.Collections.Allocator.Domain.md).

```csharp
using UnityEngine;
using Unity.Collections;

public class MemoryLabelExample : MonoBehaviour
{
    static readonly MemoryLabel myMemoryLabel = new MemoryLabel("MyArea", "MyObject", Allocator.Persistent);

    NativeArray<int> myArray;

    void Start()
    {
        // Create array with fixed length and memory label
        myArray = new NativeArray<int>(10, myMemoryLabel);

        for (int i = 0; i < myArray.Length; i++)
        {
            myArray[i] = i * 2;
        }
    }

    public void OnDestroy()
    {
        // Dispose of the array to avoid leaks
        if (myArray.IsCreated)
        {
            myArray.Dispose();
        }
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [IsCreated](Unity.Collections.MemoryLabel.IsCreated.md) | Gets a value indicating whether this memory label has been created. |

### Constructors

| Constructor | Description |
| --- | --- |
| [MemoryLabel](Unity.Collections.MemoryLabel-ctor.md) | Initializes a new instance of the MemoryLabel struct. |

### Static Methods

| Method | Description |
| --- | --- |
| [SupportsAllocator](Unity.Collections.MemoryLabel.SupportsAllocator.md) | Determines whether the specified allocator supports memory labeling. |
