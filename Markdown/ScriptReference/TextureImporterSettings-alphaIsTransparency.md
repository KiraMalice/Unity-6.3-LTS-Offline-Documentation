---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureImporterSettings-alphaIsTransparency.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureImporterSettings-alphaIsTransparency.html"
source_sha256: 9f06da36ad625fb48bf943f8da22a66befadeb34f12e6f02fd039a5c77add6d2
---

# [TextureImporterSettings](TextureImporterSettings.md).alphaIsTransparency

## Declaration

```csharp
public bool alphaIsTransparency;
```

### Description

If the alpha channel of your texture represents transparency, enable this property to dilate the color channels of visible texels into fully transparent areas. This effectively adds padding around transparent areas that prevents filtering artifacts from forming on their edges. Unity does not support this property for HDR textures.  
  
This property makes the color data of invisible texels undefined. Disable this property to preserve invisible texels' original color data.
