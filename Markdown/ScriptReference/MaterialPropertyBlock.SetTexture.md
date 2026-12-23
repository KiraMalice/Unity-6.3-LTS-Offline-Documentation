---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialPropertyBlock.SetTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialPropertyBlock.SetTexture.html"
source_sha256: 72ec293e4c1a0a1775c1674b570709acb75a305e9362120373e86ae67b2ae4b5
---

# [MaterialPropertyBlock](MaterialPropertyBlock.md).SetTexture

## Declaration

```csharp
public void SetTexture(string name,
Texture value);
```

## Declaration

```csharp
public void SetTexture(int nameID,
Texture value);
```

## Declaration

```csharp
public void SetTexture(string name,
RenderTexture value,
Rendering.RenderTextureSubElement element);
```

## Declaration

```csharp
public void SetTexture(int nameID,
RenderTexture value,
Rendering.RenderTextureSubElement element);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The name of the property. |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| value | The [Texture](Texture.md) to set. |
| element | Optional parameter that specifies the type of data to set from the RenderTexture. |

### Description

Set a texture property.

Adds a property to the block. If a texture property with the given name already exists, the old value is replaced.  
  
By specifying a `RenderTextureSubElement`, you can indicate which type of data to set from the RenderTexture. The possible options are: [RenderTextureSubElement.Color](Rendering.RenderTextureSubElement.Color.md), [RenderTextureSubElement.Depth](Rendering.RenderTextureSubElement.Depth.md), and [RenderTextureSubElement.Stencil](Rendering.RenderTextureSubElement.Stencil.md).  
  
Additional resources: [SetColor](MaterialPropertyBlock.SetColor.md), [SetVector](MaterialPropertyBlock.SetVector.md), [SetFloat](MaterialPropertyBlock.SetFloat.md), [SetMatrix](MaterialPropertyBlock.SetMatrix.md), [RenderTextureSubElement](Rendering.RenderTextureSubElement.md).
