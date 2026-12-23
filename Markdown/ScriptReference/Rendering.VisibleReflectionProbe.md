---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.VisibleReflectionProbe.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.VisibleReflectionProbe.html"
source_sha256: 0177694fbe3925e5774bcc6a3efa2551bd34636447caba28bef9186c4cd31901
---

# VisibleReflectionProbe

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Holds data of a visible reflection reflectionProbe.

After [ScriptableRenderContext.Cull](Rendering.ScriptableRenderContext.Cull.md) is done, [CullingResults.visibleReflectionProbes](Rendering.CullingResults-visibleReflectionProbes.md) will contain an array of reflection reflectionProbes that are visible. The visible reflection reflectionProbe structure contains packed
information for most commonly used [ReflectionProbe](ReflectionProbe.md) variables, and a VisibleReflectionProbe.probe reference to the component itself.  
  
Additional resources: [CullingResults.visibleReflectionProbes](Rendering.CullingResults-visibleReflectionProbes.md), [ReflectionProbe](ReflectionProbe.md).

### Properties

| Property | Description |
| --- | --- |
| [blendDistance](Rendering.VisibleReflectionProbe-blendDistance.md) | Probe blending distance. |
| [bounds](Rendering.VisibleReflectionProbe-bounds.md) | The probe's world space axis-aligned bounding box in which the probe can contribute to reflections. |
| [center](Rendering.VisibleReflectionProbe-center.md) | The center of the probe's bounding box in which the probe can contribute to reflections. The center is relative to the position of the probe. |
| [hdrData](Rendering.VisibleReflectionProbe-hdrData.md) | Shader data for probe HDR texture decoding. |
| [importance](Rendering.VisibleReflectionProbe-importance.md) | Probe importance. |
| [isBoxProjection](Rendering.VisibleReflectionProbe-isBoxProjection.md) | Should probe use box projection. |
| [localToWorldMatrix](Rendering.VisibleReflectionProbe-localToWorldMatrix.md) | Probe transformation matrix. |
| [reflectionProbe](Rendering.VisibleReflectionProbe-reflectionProbe.md) | Accessor to ReflectionProbe component. |
| [texture](Rendering.VisibleReflectionProbe-texture.md) | Probe texture. |
