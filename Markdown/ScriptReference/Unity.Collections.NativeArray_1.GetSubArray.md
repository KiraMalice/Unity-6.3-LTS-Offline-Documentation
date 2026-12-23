---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.NativeArray_1.GetSubArray.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.NativeArray_1.GetSubArray.html"
source_sha256: 293ca3d0f66c6c565c520f0e19af3af4d714f54ec30e87bd1574c0b8495c3015
---

# [NativeArray<T0>](Unity.Collections.NativeArray_1.md).GetSubArray

## Declaration

```csharp
public NativeArray<T> GetSubArray(int start,
int length);
```

### Parameters

| Parameter | Description |
| --- | --- |
| start | The start index of the sub array. |
| length | The length of the sub array. |

### Returns

**NativeArray<T>**
A view into the array that aliases the original array, which can't be disposed.

### Description

Gets a view into an array starting at the specified index.
