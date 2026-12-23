---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material-renderQueue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material-renderQueue.html"
source_sha256: 7a48c3da02eab1f5def247c9e2157740f1d14d8aeaaab81983254b7ed36d7384
---

# [Material](Material.md).renderQueue

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public int renderQueue;
```

### Description

The render queue to use as an override on this material.

Use this property to override the render queue of the material, to change when Unity draws GameObjects that use the material.  
  
Use a value of '-1' to use the default render queue value from the shader.  
  
Note: When Unity runs in batch mode, Scriptable Render Pipelines (SRPs) are only loaded the first time something renders. Loading an SRP modifies the subshader selected for a given material, which can change the value of this property.  
  
Additional resources: [RenderQueue](Rendering.RenderQueue.md), [Render queues and sorting behaviours in the Built-in Render Pipeline](../Manual/built-in-rendering-order.md).
