---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.LightEvent.BeforeShadowMapPass.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.LightEvent.BeforeShadowMapPass.html"
source_sha256: 28089fa7166f4bd29adb848717907477c8ba0a2846c377c8dd290d509ae60676
---

# [LightEvent](Rendering.LightEvent.md).BeforeShadowMapPass

## Declaration

```csharp

```

### Description

Before shadowmap pass is rendered.

When this event is triggered, the shadowmap render target has been set and cleared, but shadow casters in the pass have not yet been rendered.  
  
This event differs from [LightEvent.BeforeShadowMap](Rendering.LightEvent.BeforeShadowMap.md) in that for light types that render shadows using multiple passes, the event triggers before each pass. Additional control over when this event triggers can be achieved by passing a [ShadowMapPass](Rendering.ShadowMapPass.md) mask to [Light.AddCommandBuffer](Light.AddCommandBuffer.md).
