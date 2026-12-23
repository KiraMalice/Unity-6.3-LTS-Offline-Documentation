---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect.HasMesh.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect.HasMesh.html"
source_sha256: d3aab0bd587d3d2b461f100d5eb8ca109b99b73838e6c1d2ff35d927036d63c2
---

# [VisualEffect](VFX.VisualEffect.md).HasMesh

## Declaration

```csharp
public bool HasMesh(int nameID);
```

## Declaration

```csharp
public bool HasMesh(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |

### Description

Checks if the Visual Effect can override a Mesh with the name you pass in.
