---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.TextureSlotCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.TextureSlotCount.html"
source_sha256: 0573836812aebabab7db8a9ca9b91cd712bff380689fa816ca7a5e0468d3274a
---

# TextureSlotCount

enumeration

## Declaration

```csharp

```

### Description

The number of textures that UI Toolkit can bind simultaneously to the shader to reduce draw calls.

Additional resources: [PanelSettings.textureSlotCount](UIElements.PanelSettings-textureSlotCount.md)

### Properties

| Property | Description |
| --- | --- |
| [One](UIElements.TextureSlotCount.One.md) | UI Toolkit can bind only one texture to the shader at once. No dynamic branching is required to select the texture. |
| [Two](UIElements.TextureSlotCount.Two.md) | UI Toolkit can bind up to two textures to the shader at once. It uses one dynamic branch to select the appropriate texture. |
| [Four](UIElements.TextureSlotCount.Four.md) | UI Toolkit can bind up to four textures to the shader at once. It uses two nested dynamic branches to select the appropriate texture. |
| [Eight](UIElements.TextureSlotCount.Eight.md) | UI Toolkit can bind up to eight textures to the shader at once. It uses three nested dynamic branches to select the appropriate texture. /// |
