---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.UnsafeUtility.MemSet.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.UnsafeUtility.MemSet.html"
source_sha256: 0f92f7b51316c279527d48e69b961d3cf4a63ebd93d266d6dde4d13ebd5255a8
---

# [UnsafeUtility](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.md).MemSet

## Declaration

```csharp
public static void MemSet(void* destination,
byte value,
long size);
```

### Parameters

| Parameter | Description |
| --- | --- |
| destination | A pointer to the start of the memory block that you want to fill. Ensure that the memory region has space equal to or greater than the specified size to avoid overflow. |
| value | The byte value used to fill the memory block. This value is duplicated throughout the entire specified size of the block. |
| size | The number of bytes to set in the memory block. Ensure that this size does not exceed the capacity of the destination buffer to prevent memory corruption. |

### Description

Sets a block of memory to a specified byte value for a defined size.

The `MemSet` method fills a specified block of memory with a given byte value. This operation is useful for initializing memory to a known state, such as setting a buffer to zero or another specific value. Properly initializing memory can prevent data leaks and ensure predictable behavior in memory management.

```csharp
using UnityEngine;
using Unity.Collections.LowLevel.Unsafe;

public class MemSetExample : MonoBehaviour
{
    void Start()
    {
        int bufferSize = 10;

        // Allocate a buffer using stackalloc
        unsafe
        {
            byte* buffer = stackalloc byte[bufferSize];

            // Use MemSet to initialize buffer with the value 0xFF
            UnsafeUtility.MemSet(buffer, 0xFF, bufferSize);

            // Output the initialized buffer to verify the result
            Debug.Log("Buffer contents after MemSet:");
            for (int i = 0; i < bufferSize; i++)
            {
                Debug.Log(buffer[i]);  // Expected output: 255 (0xFF) for each element
            }
        }
    }
}
```

Additional resources: [UnsafeUtility.MemCpy](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.MemCpy.md).
