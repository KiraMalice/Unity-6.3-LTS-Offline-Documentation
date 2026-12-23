---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderTexture-antiAliasing.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderTexture-antiAliasing.html"
source_sha256: 91e6ef54117fd1e5705776067e640ca16753950d4a6a0b24a769a09e861460e3
---

# [RenderTexture](RenderTexture.md).antiAliasing

[Switch to Manual](../Manual/class-RenderTexture.md "Go to RenderTexture Component in the Manual")

## Declaration

```csharp
public int antiAliasing;
```

### Description

The antialiasing level for the RenderTexture.

Anti-aliasing value indicates the number of samples per pixel. The value can be `1`, `2`, `4` or `8`. If unsupported by the hardware or rendering API, the greatest supported number of samples less than the indicated number is used.  
  
When a RenderTexture is using anti-aliasing, then any rendering into it will happen into the multi-sampled
texture, which will be "resolved" into a regular texture when switching to another render target. To the rest
of the system only this "resolved" surface is visible.
