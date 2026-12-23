---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchRendererGroup.UnregisterMesh.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchRendererGroup.UnregisterMesh.html"
source_sha256: d8b8b99e9123a4cc2f5547675e33fa0b0872502ca9e96ec8de611be2fa60a068
---

# [BatchRendererGroup](Rendering.BatchRendererGroup.md).UnregisterMesh

## Declaration

```csharp
public void UnregisterMesh(Rendering.BatchMeshID mesh);
```

### Parameters

| Parameter | Description |
| --- | --- |
| mesh | `BatchRendererGroup` mesh ID. |

### Description

Unregister the mesh ID associated with `BatchRendererGroup`. Each deregistration of a specific mesh reduces its number of owners by 1.
