---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.UnsafeUtility.ReleaseGCObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.UnsafeUtility.ReleaseGCObject.html"
source_sha256: 8cd74fdb852d2c72bc03f5ce3f55abe185a526d2e4694e055347f831026b1a0f
---

# [UnsafeUtility](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.md).ReleaseGCObject

## Declaration

```csharp
public static void ReleaseGCObject(ulong gcHandle);
```

### Parameters

| Parameter | Description |
| --- | --- |
| gcHandle | The handle associated with the pinned object. |

### Description

Releases a GC handle obtained from [UnsafeUtility.PinGCObjectAndGetAddress](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.PinGCObjectAndGetAddress.md) or [UnsafeUtility.PinGCArrayAndGetDataAddress](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.PinGCArrayAndGetDataAddress.md).

The `ReleaseGCObject` method unpins an object, allowing the garbage collector to manage its memory freely. Use this method to prevent resource leaks. Ensure you release each handle after finishing direct memory operations.

```csharp
using Unity.Collections.LowLevel.Unsafe;
using UnityEngine;

public class ReleaseGCObjectExample : MonoBehaviour
{
    private struct MyStruct
    {
        public int value;
    }

    void Start()
    {
        // Box a struct
        object boxedStruct = new MyStruct { value = 10 };

        // Pin the object and get a GC handle
        unsafe
        {
            void* dataPtr = UnsafeUtility.PinGCObjectAndGetAddress(boxedStruct, out ulong gcHandle);

            // Access and modify data
            int objectHeaderSize = UnsafeUtility.SizeOf<long>() * 2;
            int* valuePtr = (int*)((byte*)dataPtr + objectHeaderSize);
            *valuePtr = 20;

            // Release the GC handle
            UnsafeUtility.ReleaseGCObject(gcHandle);
        }

        // Verify modification
        MyStruct modifiedStruct = (MyStruct)boxedStruct;
        Debug.Log($"Modified value: {modifiedStruct.value}"); // Outputs: 20

        // Confirm handle release
        Debug.Log("GC handle released.");
    }
}
```

Additional resources: [UnsafeUtility.PinGCObjectAndGetAddress](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.PinGCObjectAndGetAddress.md), [UnsafeUtility.PinGCArrayAndGetDataAddress](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.PinGCArrayAndGetDataAddress.md).
