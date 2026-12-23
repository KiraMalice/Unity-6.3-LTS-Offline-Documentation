---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.GraphicsStateCollection.GraphicsState.SetRenderStateData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.GraphicsStateCollection.GraphicsState.SetRenderStateData.html"
source_sha256: f5fca1b869b394216872a024d23d7210cf295f39fe097bd3061a01f199f8e1c6
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [GraphicsStateCollection.GraphicsState](Experimental.Rendering.GraphicsStateCollection.GraphicsState.md).SetRenderStateData

## Declaration

```csharp
public void SetRenderStateData(Shader shader,
Rendering.PassIdentifier passId);
```

### Parameters

| Parameter | Description |
| --- | --- |
| shader | Shader to use to set the renderState data from. |
| passId | PassIdentifier to use to set the renderState data from. |

### Description

Sets the render state fields in this graphics state according to the provided shader and pass identifier.
