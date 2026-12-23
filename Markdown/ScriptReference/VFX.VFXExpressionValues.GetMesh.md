---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXExpressionValues.GetMesh.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXExpressionValues.GetMesh.html"
source_sha256: feaf69cdc7141375c7004f9304a1b366ea8fe2a3551013d381a1a8965a8360ea
---

# [VFXExpressionValues](VFX.VFXExpressionValues.md).GetMesh

## Declaration

```csharp
public Mesh GetMesh(int nameID);
```

## Declaration

```csharp
public Mesh GetMesh(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

Returns a mesh that corresponds to the bound named expression. If this entry is not available, or the type doesn't match, an exception is thrown.
