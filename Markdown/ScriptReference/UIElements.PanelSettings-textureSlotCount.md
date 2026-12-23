---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.PanelSettings-textureSlotCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.PanelSettings-textureSlotCount.html"
source_sha256: ba6f03773730d7e0a0263309e930cc131d684c3890d2c1bc1819b299552d5149
---

# [PanelSettings](UIElements.PanelSettings.md).textureSlotCount

## Declaration

```csharp
public UIElements.TextureSlotCount textureSlotCount;
```

### Description

The maximum number of textures that UI Toolkit can bind to the shader at once.

If the shader uses more than one texture slot, it applies dynamic branching to select the texture
to read from. More texture slots can help decreasing the number of draw calls, which can improve CPU
performance. However, the extra branching operations can reduce GPU performance.
