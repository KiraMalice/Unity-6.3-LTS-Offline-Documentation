---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings-spriteBatchVertexThreshold.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings-spriteBatchVertexThreshold.html"
source_sha256: 15689aa9e46f0560c9a2e4a6431eff4a3c7c599a382fed0a0c2b8369bb88a6ba
---

# [PlayerSettings](PlayerSettings.md).spriteBatchVertexThreshold

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static int spriteBatchVertexThreshold;
```

### Description

Specifies the max vertex limit for Sprite batching.

Unity will automatically batch SpriteRenderers into the same draw call if they share the same Material and fulfill other criteria. The default limit is 300 vertices and this setting allows users to override this limit in the range (300, 8000). See also: [Dynamic Batching](https://docs.unity3d.com/Manual/DrawCallBatching.html).
