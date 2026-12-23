---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.UnsafeUtility.WriteArrayElementWithStride.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.UnsafeUtility.WriteArrayElementWithStride.html"
source_sha256: 86326bf3942c4462f2a5defe1e955ca38ba7b8caf001cccf164e78326a723874
---

# [UnsafeUtility](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.md).WriteArrayElementWithStride

## Declaration

```csharp
public static void WriteArrayElementWithStride(void* destination,
int index,
int stride,
T value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| destination | Memory pointer. |
| index | Array index. |
| stride | Stride. |
| value | Value to write. |

### Description

Write array element with stride.
