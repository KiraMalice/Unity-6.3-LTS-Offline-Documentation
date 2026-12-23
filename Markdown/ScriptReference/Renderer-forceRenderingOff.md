---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Renderer-forceRenderingOff.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Renderer-forceRenderingOff.html"
source_sha256: 3d8942f463411019850b54f38ca2ee6356011e4b628818fb2072de9b77186ec5
---

# [Renderer](Renderer.md).forceRenderingOff

## Declaration

```csharp
public bool forceRenderingOff;
```

### Description

Allows turning off rendering for a specific component.

This is useful for manually controlling the rendering of a component. Such as in a case of custom visibility culling.  
  
 Note that the enabled state of the render component does not change, but it is simply excluded from being rendered.
