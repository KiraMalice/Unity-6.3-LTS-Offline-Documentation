---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader.SetGlobalTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader.SetGlobalTexture.html"
source_sha256: fba6554b10cf15b0d04a90f54af7f7221acdac17cf6c6c96b94823ddd7214a78
---

# [Shader](Shader.md).SetGlobalTexture

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public static void SetGlobalTexture(string name,
Texture value);
```

## Declaration

```csharp
public static void SetGlobalTexture(int nameID,
Texture value);
```

## Declaration

```csharp
public static void SetGlobalTexture(string name,
RenderTexture value,
Rendering.RenderTextureSubElement element);
```

## Declaration

```csharp
public static void SetGlobalTexture(int nameID,
RenderTexture value,
Rendering.RenderTextureSubElement element);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |
| value | The texture to set. |
| element | Optional parameter that specifies the type of data to set from the RenderTexture. |

### Description

Sets a global texture property for all shaders.

Global properties are used if a shader needs them but the material does
not have them defined (for example, if the shader does not expose them
in `Properties` block).  
  
Usually this is used if you have a set of custom shaders that all use
the same "global" texture (for example, custom diffuse-lighting cubemap).
Then you can set the global property from script and don't have to setup
the same texture in all materials.  
  
By specifying a `RenderTextureSubElement`, you can indicate which type of data to set from the RenderTexture. The possible options are: [RenderTextureSubElement.Color](Rendering.RenderTextureSubElement.Color.md), [RenderTextureSubElement.Depth](Rendering.RenderTextureSubElement.Depth.md), and [RenderTextureSubElement.Stencil](Rendering.RenderTextureSubElement.Stencil.md).  
  
Additional resources: [SetGlobalColor](Shader.SetGlobalColor.md), [SetGlobalFloat](Shader.SetGlobalFloat.md); [Material](Material.md) class, [ShaderLab documentation](../Manual/Shaders.md), [RenderTextureSubElement](Rendering.RenderTextureSubElement.md).
