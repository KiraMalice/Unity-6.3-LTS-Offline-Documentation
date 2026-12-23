---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo.SupportsVertexAttributeFormat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo.SupportsVertexAttributeFormat.html"
source_sha256: ef584acb92b7f2e8fead669967febf2419cc11cd7935c9a7f9a12c2e5d7e899a
---

# [SystemInfo](SystemInfo.md).SupportsVertexAttributeFormat

## Declaration

```csharp
public static bool SupportsVertexAttributeFormat(Rendering.VertexAttributeFormat format,
int dimension);
```

### Parameters

| Parameter | Description |
| --- | --- |
| format | The [VertexAttributeFormat](Rendering.VertexAttributeFormat.md) format to look up. |
| dimension | The dimension of vertex data to check for. |

### Returns

**bool**
True if the format with the given dimension is supported.

### Description

Indicates whether the given combination of a vertex attribute format and dimension is supported on this device.

Not all [VertexAttributeFormat](Rendering.VertexAttributeFormat.md) and dimension combinations are supported.
The most common restriction is that format and dimension data size must be a multiple of 4 bytes, so
for example [VertexAttributeFormat.UNorm8](Rendering.VertexAttributeFormat.UNorm8.md) with dimensions below 4 are not supported.
Some platforms or devices might have more limitations, for example [VertexAttributeFormat.Float16](Rendering.VertexAttributeFormat.Float16.md)
is not supported by some mobile phones.  
  
Additional resources: [VertexAttributeFormat](Rendering.VertexAttributeFormat.md), [VertexAttributeDescriptor](Rendering.VertexAttributeDescriptor.md).
