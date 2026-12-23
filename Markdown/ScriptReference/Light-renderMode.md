---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Light-renderMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Light-renderMode.html"
source_sha256: 18c6767a474a6108190d14147d45708189e01abf6ba0f84a2f3eab9c06f2783b
---

# [Light](Light.md).renderMode

[Switch to Manual](../Manual/class-Light.md "Go to Light Component in the Manual")

## Declaration

```csharp
public LightRenderMode renderMode;
```

### Description

Controls how often the light's contribution is calculated during rendering.

The render mode of a light determines how Unity calculates and applies lighting to objects in the Scene. Depending on the selected mode, lighting is evaluated either per pixel or per vertex. Unity provides three render modes: [LightRenderMode.Auto](LightRenderMode.Auto.md), [LightRenderMode.ForceVertex](LightRenderMode.ForceVertex.md), and [LightRenderMode.ForcePixel](LightRenderMode.ForcePixel.md).

- [LightRenderMode.Auto](LightRenderMode.Auto.md): Unity automatically selects the best lighting evaluation mode based on performance and quality considerations.
- [LightRenderMode.ForceVertex](LightRenderMode.ForceVertex.md): Forces lighting to be calculated per vertex. This mode is faster and uses fewer resources but might result in less smooth lighting unless the geometry is highly tessellated.
- [LightRenderMode.ForcePixel](LightRenderMode.ForcePixel.md): Forces lighting to be calculated per pixel, offering the highest visual fidelity. Pixel lighting is required for certain effects, such as bumpmapping and specular highlights. However, it requires more rendering time and is slower compared to vertex lighting.

Lighting render modes allow developers to balance visual quality and performance based on the requirements of their project. Pixel lighting provides high-quality results for advanced effects and is compatible with pipelines like HDRP, which exclusively support pixel lighting. Conversely, vertex lighting is useful in performance-critical scenarios, such as mobile or VR applications.  
  
Choose [LightRenderMode.Auto](LightRenderMode.Auto.md) in most cases, as Unity automatically determines the optimal mode for the platform and current rendering pipeline. Use [LightRenderMode.ForcePixel](LightRenderMode.ForcePixel.md) in high-fidelity applications where effects such as bumpmapping or specular highlights are necessary. Choose [LightRenderMode.ForceVertex](LightRenderMode.ForceVertex.md) for scenes targeting low-power devices or where performance is the priority.
