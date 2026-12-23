---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.GraphicsSettings-cameraRelativeLightCulling.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.GraphicsSettings-cameraRelativeLightCulling.html"
source_sha256: 6be4991da79bec74552605dbf209415ef57b70d88d30797d3d063b6c944a169d
---

# [GraphicsSettings](Rendering.GraphicsSettings.md).cameraRelativeLightCulling

## Declaration

```csharp
public static bool cameraRelativeLightCulling;
```

### Description

Enable or disable using the camera position as the reference point for culling lights.

When Unity culls distant lights, a light that's far away from the world space origin can flicker. The flickering happens because GameObject coordinates become increasingly less precise as they get further away, so the light moves in and out of culling range.  
  
 If you set `cameraRelativeLightCulling` to `true`, Unity uses the camera position as the reference point for culling lights instead of the world space origin. This can reduce flickering.  
  
 If a light is closer to the world space origin than the camera position, setting `cameraRelativeLightCulling` to `true` may introduce flickering or make it worse. You can use the following approaches instead:

- Reduce [Camera.farClipPlane](Camera-farClipPlane.md) to avoid the distance of lights becoming too large for precise calculations.
- Make everything in your scene smaller, to reduce distances across your whole scene.

Additional resources: [GraphicsSettings.cameraRelativeShadowCulling](Rendering.GraphicsSettings-cameraRelativeShadowCulling.md)
