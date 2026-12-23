---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.LightEvent.AfterScreenspaceMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.LightEvent.AfterScreenspaceMask.html"
source_sha256: 25cee99a8e428be44552e7f1a3db8a1ef21479303b98921141c241795b66b8a2
---

# [LightEvent](Rendering.LightEvent.md).AfterScreenspaceMask

## Declaration

```csharp

```

### Description

After directional light screenspace shadow mask is computed.

Directional lights when using non-mobile shadows "gather" shadowmap into a screenspace buffer and do PCF filtering
during this step. Later on actual object rendering just samples this screenspace buffer.  
  
This light event will execute command buffers when the screenspace mask is computed, and the active render target is still the screenspace mask.
