---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.VisibleLight.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.VisibleLight.html"
source_sha256: 20a068bf3eed6050602a837a218f5bcbf0038c1501e9e26e4ba0e853849d9fa7
---

# VisibleLight

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Holds data of a visible light.

After [ScriptableRenderContext.Cull](Rendering.ScriptableRenderContext.Cull.md) is done, [CullingResults.visibleLights](Rendering.CullingResults-visibleLights.md) will contain an array of lights that are visible. The visible light structure contains packed
information for most commonly used [Light](Light.md) variables, and a [VisibleLight.light](Rendering.VisibleLight-light.md) reference to the Light component itself.  
  
Additional resources: [CullingResults.visibleLights](Rendering.CullingResults-visibleLights.md), [Light](Light.md).

### Properties

| Property | Description |
| --- | --- |
| [areaSize](Rendering.VisibleLight-areaSize.md) | Rectangle light: 2D size. Disc lights: .x is radius. Tube lights: .x is length. |
| [finalColor](Rendering.VisibleLight-finalColor.md) | Light color multiplied by intensity. |
| [forcedVisible](Rendering.VisibleLight-forcedVisible.md) | Has the light been forced to be visibile. |
| [innerSpotAngle](Rendering.VisibleLight-innerSpotAngle.md) | Falloff of the spotlight inner cone from the outer cone. |
| [intersectsFarPlane](Rendering.VisibleLight-intersectsFarPlane.md) | Light intersects far clipping plane. |
| [intersectsNearPlane](Rendering.VisibleLight-intersectsNearPlane.md) | Light intersects near clipping plane. |
| [light](Rendering.VisibleLight-light.md) | Accessor to Light component. |
| [lightType](Rendering.VisibleLight-lightType.md) | Light type. |
| [localToWorldMatrix](Rendering.VisibleLight-localToWorldMatrix.md) | Light transformation matrix. |
| [range](Rendering.VisibleLight-range.md) | Light range. |
| [screenRect](Rendering.VisibleLight-screenRect.md) | Light's influence rectangle on screen. |
| [spotAngle](Rendering.VisibleLight-spotAngle.md) | Spot light angle. |
