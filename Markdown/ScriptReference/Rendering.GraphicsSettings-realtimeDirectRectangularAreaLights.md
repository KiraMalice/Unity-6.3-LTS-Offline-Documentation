---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.GraphicsSettings-realtimeDirectRectangularAreaLights.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.GraphicsSettings-realtimeDirectRectangularAreaLights.html"
source_sha256: 7819dbbed21e0c3dd2e28028f9107b67c29d75a367d69ee80ccff84b5e9432ad
---

# [GraphicsSettings](Rendering.GraphicsSettings.md).realtimeDirectRectangularAreaLights

## Declaration

```csharp
public static bool realtimeDirectRectangularAreaLights;
```

### Description

Is the current render pipeline capable of rendering direct lighting for rectangular area Lights?

The current render pipeline can use this property to indicate that it is capable of rendering direct lighting for rectangular area Lights.
If it is false, direct lighting for rectangular area Lights is assumed to be baked..  
  
Additional resources: [GraphicsSettings.defaultRenderPipeline](Rendering.GraphicsSettings-defaultRenderPipeline.md).
