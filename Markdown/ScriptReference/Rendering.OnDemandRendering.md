---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.OnDemandRendering.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.OnDemandRendering.html"
source_sha256: 2d5ccfea02e52095f42efc7e2b4d59c7c97764b710a4d500f7d2fa92012b6c69
---

# OnDemandRendering

class in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Use the OnDemandRendering class to control and query information about your application's rendering speed independent from all other subsystems (such as physics, input, or animation).

If you use this with Optimized Frame Pacing on Android, and if you're also using OpenGL ES, Optimized Frame Pacing is most effective when the frame rate is either 20, 30, or 60 frames per second. To make sure that you render at one of these frame rates, use OnDemandRendering.effectiveRenderframerate.  
  
Vulkan is less strict and allows a greater number of valid frame rates.  
  
If you request an incompatible frame rate, the application renders at the highest frame rate possible. However, if the renderFrameInterval is too high, the application might become unresponsive because the time between rendered frames also becomes too high.  
  
Note about event execution:  
The diagram on the Manual page [Order of execution for event functions](../Manual/execution-order.md) describes the execution order for events in each frame. However, render-specific events, including those for Scene rendering, Gizmo rendering, GUI rendering, and End of frame sections, don't occur during frames that Unity doesn't render (when [OnDemandRendering.willCurrentFrameRender](Rendering.OnDemandRendering-willCurrentFrameRender.md) is false).

### Static Properties

| Property | Description |
| --- | --- |
| [effectiveRenderFrameRate](Rendering.OnDemandRendering-effectiveRenderFrameRate.md) | The current estimated rate of rendering in frames per second rounded to the nearest integer. |
| [renderFrameInterval](Rendering.OnDemandRendering-renderFrameInterval.md) | Get or set the current frame rate interval. To restore rendering back to the value of Application.targetFrameRate or QualitySettings.vSyncCount set this to 0 or 1. |
| [willCurrentFrameRender](Rendering.OnDemandRendering-willCurrentFrameRender.md) | True if the current frame will be rendered. |
