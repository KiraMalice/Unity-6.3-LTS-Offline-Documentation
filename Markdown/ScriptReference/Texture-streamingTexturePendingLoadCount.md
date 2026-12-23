---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Texture-streamingTexturePendingLoadCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Texture-streamingTexturePendingLoadCount.html"
source_sha256: 05d072f65b1fcb96acd27f3a883ae8896a404e1daf6582bb408f5c77c991a885
---

# [Texture](Texture.md).streamingTexturePendingLoadCount

## Declaration

```csharp
public static ulong streamingTexturePendingLoadCount;
```

### Description

Number of streaming Textures with outstanding mipmaps to be loaded.

When adding a new camera it can take a few frames to detect which new Textures need to be loaded. Therefore this value can't be relied upon immediately. If any objects move or the camera moves then this value will change so it's not guaranteed to drop to zero.
When implementing camera cuts it is recommended you have a minimum time to allow mipmap levels to be calculated and maximum time to wait before doing the cut. This property can be used with a value between the min and max time in order to cut earlier if the mipmaps are loaded in time.  
  
The minimum time is dependent on the number of renderers in the Scene and the number that are processed each frame. A minimum frame delay can be calculated as ([Texture.streamingRendererCount](Texture-streamingRendererCount.md) + ([QualitySettings.streamingMipmapsRenderersPerFrame](QualitySettings-streamingMipmapsRenderersPerFrame.md)-1)) / [QualitySettings.streamingMipmapsRenderersPerFrame](QualitySettings-streamingMipmapsRenderersPerFrame.md).
The maximum time should be an acceptable delay to a user. E.g. 0.5 seconds (or 30 frames at 60Hz).  
  
Additional resources: [Texture.streamingRendererCount](Texture-streamingRendererCount.md), [QualitySettings.streamingMipmapsRenderersPerFrame](QualitySettings-streamingMipmapsRenderersPerFrame.md), [Texture.streamingTextureLoadingCount](Texture-streamingTextureLoadingCount.md)
