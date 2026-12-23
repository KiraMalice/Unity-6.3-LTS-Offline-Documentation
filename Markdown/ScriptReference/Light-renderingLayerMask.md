---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Light-renderingLayerMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Light-renderingLayerMask.html"
source_sha256: 66b1911e6c1c6ddb725749715aa671a130b2fc54588d82934400e1cfdcc5e67e
---

# [Light](Light.md).renderingLayerMask

[Switch to Manual](../Manual/class-Light.md "Go to Light Component in the Manual")

## Declaration

```csharp
public int renderingLayerMask;
```

### Description

Determines which rendering LayerMask this Light affects.

When using a Scriptable Render Pipeline, you can specify an additional rendering-specific LayerMask. During shadow passes, this filters Renderers based on the Light and the Renderers rendering LayerMask.
