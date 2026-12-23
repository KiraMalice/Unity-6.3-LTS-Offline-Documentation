---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureImporter-alphaIsTransparency.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureImporter-alphaIsTransparency.html"
source_sha256: 93f891702deecbbbac8bb1a7d9332b3fa56bd32037dafb1b7423e89fa1ff6a42
---

# [TextureImporter](TextureImporter.md).alphaIsTransparency

[Switch to Manual](../Manual/class-TextureImporter.md "Go to TextureImporter Component in the Manual")

## Declaration

```csharp
public bool alphaIsTransparency;
```

### Description

If the alpha channel of your texture represents transparency, enable this property to dilate the color channels of visible texels into fully transparent areas. This effectively adds padding around transparent areas that prevents filtering artifacts from forming on their edges. Unity does not support this property for HDR textures.  
  
This property makes the color data of invisible texels undefined. Disable this property to preserve invisible texels' original color data.
