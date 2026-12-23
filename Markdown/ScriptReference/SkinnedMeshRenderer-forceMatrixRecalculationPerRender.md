---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SkinnedMeshRenderer-forceMatrixRecalculationPerRender.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SkinnedMeshRenderer-forceMatrixRecalculationPerRender.html"
source_sha256: 5939d1fe6bb87cd059951f7a148dac4ae3cb519556bf79e2fc790ffe71ce667e
---

# [SkinnedMeshRenderer](SkinnedMeshRenderer.md).forceMatrixRecalculationPerRender

[Switch to Manual](../Manual/class-SkinnedMeshRenderer.md "Go to SkinnedMeshRenderer Component in the Manual")

## Declaration

```csharp
public bool forceMatrixRecalculationPerRender;
```

### Description

Forces the Skinned Mesh to recalculate its matricies when rendered

This property must be set in cases where the user would like to manually render a skinned mesh multiple times within a single update, an example of this would be rendering out the results of an animation to a texture.
