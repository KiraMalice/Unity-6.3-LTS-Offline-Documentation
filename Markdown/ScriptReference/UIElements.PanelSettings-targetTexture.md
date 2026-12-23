---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.PanelSettings-targetTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.PanelSettings-targetTexture.html"
source_sha256: af69f82e65dbb4e83504678568264959e31c57e828886c9cd6150668e72eb1a3
---

# [PanelSettings](UIElements.PanelSettings.md).targetTexture

## Declaration

```csharp
public RenderTexture targetTexture;
```

### Description

Specifies a Render Texture to render the panel's UI on.

This can be used to display UI on a 3D geometry in the Scene, to perform manual UI post-processing, or
render the UI on a MSAA-enabled Render Texture.  
  
 When the project color space is linear, you should use a Render Texture whose format is
GraphicsFormat.R8G8B8A8\_SRGB.  
  
 When the project color space is gamma, you should use a Render Texture whose format is
GraphicsFormat.R8G8B8A8\_UNorm.
