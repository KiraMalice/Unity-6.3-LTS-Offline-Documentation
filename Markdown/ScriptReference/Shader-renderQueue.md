---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader-renderQueue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader-renderQueue.html"
source_sha256: 7264250e7c53f5fa877313115ced5be33ed4655351c35d5b3930fa37419a8f8a
---

# [Shader](Shader.md).renderQueue

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public int renderQueue;
```

### Description

The default render queue for this shader. (Read Only)

Since different Render Pipelines require different render passes a shader's render queue depends on the active Render Pipeline.
Note: When Unity runs in batch mode, Scriptable Render Pipelines (SRPs) are only loaded the first time something renders. Loading an SRP modifies the subshader selected for a given material, which can change the value of this property.  
  
Additional resources: [RenderQueue](Rendering.RenderQueue.md), [Render queues and sorting behaviours in the Built-in Render Pipeline](../Manual/built-in-rendering-order.md).
