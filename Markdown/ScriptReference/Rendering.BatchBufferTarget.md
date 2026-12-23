---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchBufferTarget.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchBufferTarget.html"
source_sha256: baf8b4078570a8b77855d1385cf2a77de7edd538f503eef31ca8a81156f21e7c
---

# BatchBufferTarget

enumeration

## Declaration

```csharp

```

### Description

Expected target for the buffer passed to [BatchRendererGroup.AddBatch](Rendering.BatchRendererGroup.AddBatch.md).

.

### Properties

| Property | Description |
| --- | --- |
| [Unknown](Rendering.BatchBufferTarget.Unknown.md) | This is the default uninitialized value for this enum. It is here as a placeholder. Unity will never return this, and you will never use it. |
| [UnsupportedByUnderlyingGraphicsApi](Rendering.BatchBufferTarget.UnsupportedByUnderlyingGraphicsApi.md) | The Batch Renderer does not support the active graphics API because this API does not provide buffer targets for the BatchRendererGroup. |
| [RawBuffer](Rendering.BatchBufferTarget.RawBuffer.md) | If [Rendering.BatchBufferTarget] returns this value, the per batch buffer must be a raw buffer. |
| [ConstantBuffer](Rendering.BatchBufferTarget.ConstantBuffer.md) | If [Rendering.BatchBufferTarget] returns this value, the per batch buffer must be a constant buffer. |
