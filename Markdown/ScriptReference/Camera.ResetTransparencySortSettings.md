---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera.ResetTransparencySortSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera.ResetTransparencySortSettings.html"
source_sha256: 6450089b84ae52616c4e790021576df0fe941b7fe1560dcb96579f1f5772acc4
---

# [Camera](Camera.md).ResetTransparencySortSettings

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public void ResetTransparencySortSettings();
```

### Description

Resets this Camera's transparency sort settings to the default. Default transparency settings are taken from [GraphicsSettings](Rendering.GraphicsSettings.md) instead of directly from this Camera.

The rendering pipeline will, by default, take the transparency sort settings from [GraphicsSettings](Rendering.GraphicsSettings.md). This is very convenient and caters to most use cases. However, if you have the need to alter the settings per Camera, you may do so with the [Camera](Camera.md)'s APIs.  
  
Once [Camera.transparencySortMode](Camera-transparencySortMode.md) or [Camera.transparencySortAxis](Camera-transparencySortAxis.md) are called from the script, the rendering pipeline ignores the settings in the [GraphicsSettings](Rendering.GraphicsSettings.md) and takes the settings directly from the Camera.  
  
Calling this method causes the rendering pipeline to refer to the settings in [GraphicsSettings](Rendering.GraphicsSettings.md) instead of this Camera.  
  
This works the same for SceneView Cameras as well.
