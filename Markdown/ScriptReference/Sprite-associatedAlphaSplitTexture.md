---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Sprite-associatedAlphaSplitTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Sprite-associatedAlphaSplitTexture.html"
source_sha256: 556e27797d5171f85693c2f00b257594d0320c1801ec26bb077580be1552c503
---

# [Sprite](Sprite.md).associatedAlphaSplitTexture

[Switch to Manual](../Manual/class-Sprite.md "Go to Sprite Component in the Manual")

## Declaration

```csharp
public Texture2D associatedAlphaSplitTexture;
```

### Description

Returns the Texture that contains the alpha channel from the source Texture. Unity generates this Texture under the hood for Sprites that have alpha in the source, and need to be compressed using techniques like ETC1.  
  
Returns NULL if there is no associated alpha Texture for the source Sprite. This is the case if the Sprite has not been setup to use ETC1 compression.
