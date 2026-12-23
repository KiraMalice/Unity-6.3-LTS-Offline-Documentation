---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.CopyCounterValue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.CopyCounterValue.html"
source_sha256: 72ace2ae60ea30c6e00ff68b6531cb7bd307a748882b2ed366173b1d6fbfc53c
---

# [CommandBuffer](Rendering.CommandBuffer.md).CopyCounterValue

## Declaration

```csharp
public void CopyCounterValue(ComputeBuffer src,
ComputeBuffer dst,
uint dstOffsetBytes);
```

## Declaration

```csharp
public void CopyCounterValue(ComputeBuffer src,
GraphicsBuffer dst,
uint dstOffsetBytes);
```

## Declaration

```csharp
public void CopyCounterValue(GraphicsBuffer src,
ComputeBuffer dst,
uint dstOffsetBytes);
```

## Declaration

```csharp
public void CopyCounterValue(GraphicsBuffer src,
GraphicsBuffer dst,
uint dstOffsetBytes);
```

### Parameters

| Parameter | Description |
| --- | --- |
| src | Append/consume buffer to copy the counter from. |
| dst | A buffer to copy the counter to. |
| dstOffsetBytes | Target byte offset in `dst` buffer. |

### Description

Adds a command to copy [ComputeBuffer](ComputeBuffer.md) or [GraphicsBuffer](GraphicsBuffer.md) counter value.

Note: this command can not be used on [LightEvent](Rendering.LightEvent.md) command buffers.  
  
Additional resources: [ComputeBuffer.CopyCount](ComputeBuffer.CopyCount.md) and [GraphicsBuffer.CopyCount](GraphicsBuffer.CopyCount.md).
