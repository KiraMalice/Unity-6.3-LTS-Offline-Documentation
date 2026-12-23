---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GraphicsBuffer-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GraphicsBuffer-ctor.html"
source_sha256: e1870c3feadae8678fd12d3b1ced607e65f3f5d4b654f8c81b3a335511194d09
---

# GraphicsBuffer Constructor

## Declaration

```csharp
public GraphicsBuffer(GraphicsBuffer.Target target,
GraphicsBuffer.UsageFlags usageFlags,
int count,
int stride);
```

### Parameters

| Parameter | Description |
| --- | --- |
| target | Specify how this buffer can be used within the graphics pipeline. |
| usageFlags | Select what kind of update mode the buffer will have. |
| count | Number of elements in the buffer. |
| stride | Size of one element in the buffer. For index buffers, this must be either 2 or 4 bytes. |

### Description

Create a Graphics Buffer.

Use [Release](GraphicsBuffer.Release.md) to release the buffer when no longer needed.  
  
If the buffer size exceeds the value in [SystemInfo.maxGraphicsBufferSize](SystemInfo-maxGraphicsBufferSize.md), the constructor raises an exception.  
  
Additional resources: [Graphics.RenderPrimitives](Graphics.RenderPrimitives.md).

---

## Declaration

```csharp
public GraphicsBuffer(GraphicsBuffer.Target target,
int count,
int stride);
```

### Parameters

| Parameter | Description |
| --- | --- |
| target | Specify how this buffer can be used within the graphics pipeline. |
| count | Number of elements in the buffer. |
| stride | Size of one element in the buffer. For index buffers, this must be either 2 or 4 bytes. |

### Description

Create a Graphics Buffer.

Use [Release](GraphicsBuffer.Release.md) to release the buffer when no longer needed.  
  
If the buffer size exceeds the value in [SystemInfo.maxGraphicsBufferSize](SystemInfo-maxGraphicsBufferSize.md), the constructor raises an exception.  
  
Additional resources: [Graphics.RenderPrimitives](Graphics.RenderPrimitives.md).
