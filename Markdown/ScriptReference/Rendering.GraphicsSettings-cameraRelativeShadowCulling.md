---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.GraphicsSettings-cameraRelativeShadowCulling.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.GraphicsSettings-cameraRelativeShadowCulling.html"
source_sha256: 6ddf711240ccde526bdc3888e30676111d516394c7c73d6815ad204199b8c339
---

# [GraphicsSettings](Rendering.GraphicsSettings.md).cameraRelativeShadowCulling

## Declaration

```csharp
public static bool cameraRelativeShadowCulling;
```

### Description

Enable or disable using the camera position as the reference point for culling shadows.

When Unity culls distant shadows, a shadow that's far away from the world space origin can flicker. The flickering happens because GameObject coordinates become increasingly less precise as they get further away, so the shadow moves in and out of culling range.  
  
 If you set `cameraRelativeShadowCulling` to `true`, Unity uses the camera position as the reference point for culling shadows instead of the world space origin. This can reduce flickering.  
  
 If a shadow is closer to the world space origin than the camera position, setting `cameraRelativeShadowCulling` to `true` may introduce flickering or make it worse. You can use the following approaches instead:

- Reduce [Camera.farClipPlane](Camera-farClipPlane.md) to avoid the distance of shadows becoming too large for precise calculations.
- Make everything in your scene smaller, to reduce distances across your whole scene.

Additional resources: [GraphicsSettings.cameraRelativeLightCulling](Rendering.GraphicsSettings-cameraRelativeLightCulling.md)
