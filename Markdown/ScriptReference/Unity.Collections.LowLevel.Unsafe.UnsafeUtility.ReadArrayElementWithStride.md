---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.UnsafeUtility.ReadArrayElementWithStride.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.UnsafeUtility.ReadArrayElementWithStride.html"
source_sha256: f1741e90a955c6fa3a7dffc2cc65cee340bd20210ed4f93433787c7f759d366b
---

# [UnsafeUtility](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.md).ReadArrayElementWithStride

## Declaration

```csharp
public static T ReadArrayElementWithStride(void* source,
int index,
int stride);
```

### Parameters

| Parameter | Description |
| --- | --- |
| source | Memory pointer. |
| index | Array index. |
| stride | Stride. |

### Returns

**T**
Array element.

### Description

Read array element with stride.
