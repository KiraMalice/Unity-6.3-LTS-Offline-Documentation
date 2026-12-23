---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GraphicsBuffer.CopyCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GraphicsBuffer.CopyCount.html"
source_sha256: ac494b4f59eb692845d800d8a122f561b9942107234e752e1be46ca29497a8d0
---

# [GraphicsBuffer](GraphicsBuffer.md).CopyCount

## Declaration

```csharp
public static void CopyCount(ComputeBuffer src,
ComputeBuffer dst,
int dstOffsetBytes);
```

## Declaration

```csharp
public static void CopyCount(GraphicsBuffer src,
ComputeBuffer dst,
int dstOffsetBytes);
```

## Declaration

```csharp
public static void CopyCount(ComputeBuffer src,
GraphicsBuffer dst,
int dstOffsetBytes);
```

## Declaration

```csharp
public static void CopyCount(GraphicsBuffer src,
GraphicsBuffer dst,
int dstOffsetBytes);
```

### Parameters

| Parameter | Description |
| --- | --- |
| src | The source GraphicsBuffer. |
| dst | The destination GraphicsBuffer. |
| dstOffsetBytes | The destination buffer offset in bytes. |

### Description

Copy the counter value of a GraphicsBuffer into another buffer.

Append/consume buffers (see [GraphicsBuffer.Target.Append](GraphicsBuffer.Target.Append.md) and counter buffers [GraphicsBuffer.Target.Counter](GraphicsBuffer.Target.Counter.md)) keep track of the number of elements in them with a special counter variable. CopyCount takes such a buffer as `src`, and copies its counter value into `dst` buffer at given byte offset.  
  
This is most commonly used in conjunction with [Graphics.RenderPrimitivesIndirect](Graphics.RenderPrimitivesIndirect.md), to render an arbitrary number of primitives without reading their count back to the CPU.  
  
The `src` buffer must have been created with a usage target of [GraphicsBuffer.Target.Append](GraphicsBuffer.Target.Append.md) or [GraphicsBuffer.Target.Counter](GraphicsBuffer.Target.Counter.md).  
  
On DirectX 11 and 12, the `dst` buffer must have been created with a usage target of [GraphicsBuffer.Target.Raw](GraphicsBuffer.Target.Raw.md) or [GraphicsBuffer.Target.IndirectArguments](GraphicsBuffer.Target.IndirectArguments.md). For other graphics APIs, there is no such restriction.  
  
Additional resources: [SetCounterValue](GraphicsBuffer.SetCounterValue.md).
