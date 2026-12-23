---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.WriteAccessRequiredAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.WriteAccessRequiredAttribute.html"
source_sha256: 40e5de8aa9e60604ffbe1c9d1aa7693773b9ffaf8c20a1bc97a4bddd09fdc359
---

# WriteAccessRequiredAttribute

class in
Unity.Collections.LowLevel.Unsafe

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Specify which struct method and property requires write access to be invoked.

Used in conjunction with the [ReadOnlyAttribute](Unity.Collections.ReadOnlyAttribute.md), WriteAccessRequiredAttribute lets you specify which struct method and property
requires write access to be invoked. When you add the [ReadOnly](Unity.Collections.NativeArray_1.ReadOnly.md) attribute to a native container, it indicates that only operations that read data can be
performed on the native container, and you can't use methods and properties on the native container that modify the array. The `WriteAccessRequired` attribute
indicates which methods and properties can't be used on a native container with the [ReadOnly](Unity.Collections.NativeArray_1.ReadOnly.md) attribute.

```csharp
using Unity.Collections.LowLevel.Unsafe;
using Unity.Collections;
using UnityEngine;

[NativeContainer]
public struct MyList<T> where T : struct
{
    public int Length { get; private set; }

    [WriteAccessRequired]
    public void Grow(int capacity)
    {
        // ...
    }
}

public class MyMonoBehaviour : MonoBehaviour
{
    [ReadOnly]
    MyList<int> readOnlyList;

    MyList<int> writableList = new MyList<int>();

    public void OnUpdate()
    {
        writableList.Grow(10); // Ok
        readOnlyList.Grow(10); // Illegal
    }
}
```
