---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect.HasSkinnedMeshRenderer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect.HasSkinnedMeshRenderer.html"
source_sha256: d21a43aea552c15a0fae2b85a95f5380a41f027bc47934f0627705c5f8ddde65
---

# [VisualEffect](VFX.VisualEffect.md).HasSkinnedMeshRenderer

## Declaration

```csharp
public bool HasSkinnedMeshRenderer(int nameID);
```

## Declaration

```csharp
public bool HasSkinnedMeshRenderer(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |

### Description

Checks if the Visual Effect can override a Skinned Mesh Renderer with the name you pass in.
