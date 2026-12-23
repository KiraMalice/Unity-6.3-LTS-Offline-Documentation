---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.LightEvent.BeforeScreenspaceMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.LightEvent.BeforeScreenspaceMask.html"
source_sha256: 89e11ae5bca22f006784a008c8add00303e86048850bb0bdb325bdfca6fc06ab
---

# [LightEvent](Rendering.LightEvent.md).BeforeScreenspaceMask

## Declaration

```csharp

```

### Description

Before directional light screenspace shadow mask is computed.

Directional lights when using non-mobile shadows "gather" shadowmap into a screenspace buffer and do PCF filtering
during this step. Later on actual object rendering just samples this screenspace buffer.  
  
This light event executes command buffers when the screen-space mask render target is set and cleared, and the shadow cascade parameters are set. Note that the shadow mask is not yet computed.
