---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.GraphicsTextureState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.GraphicsTextureState.html"
source_sha256: 4a1f8dda970410425e9f4032f3c2dfa7f83640e44b94a90841a279ba02782fa5
---

# GraphicsTextureState

enumeration

## Declaration

```csharp

```

### Description

The state of a [GraphicsTexture](Rendering.GraphicsTexture.md).

Describes the state of a GraphicsTexture as it is constructed, initialized, or destroyed on the render thread.

### Properties

| Property | Description |
| --- | --- |
| [Constructed](Rendering.GraphicsTextureState.Constructed.md) | The GraphicsTexture constructor has started execution. |
| [Initializing](Rendering.GraphicsTextureState.Initializing.md) | The descriptor is initialized and the work to create the GraphicsTexture has been queued on the render thread. |
| [InitializedOnRenderThread](Rendering.GraphicsTextureState.InitializedOnRenderThread.md) | The GraphicsTexture has completed creation on the render thread. |
| [DestroyQueued](Rendering.GraphicsTextureState.DestroyQueued.md) | The GraphicsTexture is queued for destruction on the render thread, but has not completed yet. |
| [Destroyed](Rendering.GraphicsTextureState.Destroyed.md) | The GraphicsTexture has been completely destroyed on the render thread. |
