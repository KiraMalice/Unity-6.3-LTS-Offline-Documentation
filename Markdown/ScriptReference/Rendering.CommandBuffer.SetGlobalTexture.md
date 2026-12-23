---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetGlobalTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetGlobalTexture.html"
source_sha256: d87d8d323bce0870f18dcb9e3feff544539fa0fb1383ae4411585f7ae53ab7d0
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetGlobalTexture

## Declaration

```csharp
public void SetGlobalTexture(string name,
Rendering.RenderTargetIdentifier value);
```

## Declaration

```csharp
public void SetGlobalTexture(int nameID,
Rendering.RenderTargetIdentifier value);
```

## Declaration

```csharp
public void SetGlobalTexture(string name,
Rendering.RenderTargetIdentifier value,
Rendering.RenderTextureSubElement element);
```

## Declaration

```csharp
public void SetGlobalTexture(int nameID,
Rendering.RenderTargetIdentifier value,
Rendering.RenderTextureSubElement element);
```

### Description

Add a "set global shader texture property" command, referencing a RenderTexture.

When the command buffer will be executed, a global shader texture property will be set at this point. The effect is as if [Shader.SetGlobalTexture](Shader.SetGlobalTexture.md) was called, but with a RenderTexture instead of a Texture.
Additional resources: [RenderTargetIdentifier](Rendering.RenderTargetIdentifier.md), [RenderTextureSubElement](Rendering.RenderTextureSubElement.md).
