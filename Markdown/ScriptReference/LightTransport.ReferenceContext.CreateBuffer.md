---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.ReferenceContext.CreateBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.ReferenceContext.CreateBuffer.html"
source_sha256: 019d3ad5fe2604e0604731da48e6889f0ba8fe3834071385aab8503f68888642
---

# [ReferenceContext](LightTransport.ReferenceContext.md).CreateBuffer

## Declaration

```csharp
public LightTransport.BufferID CreateBuffer(ulong count,
ulong stride);
```

### Parameters

| Parameter | Description |
| --- | --- |
| count | Number of elements in the buffer. |
| stride | Stride of the buffer in bytes. |

### Returns

**BufferID**
ID of the newly created buffer.

### Description

Create a new buffer for a number of elements with a given stride.
