---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialEditor.SetShader.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialEditor.SetShader.html"
source_sha256: 2d45220a2dae999dd041c89d0428ad756174add87f5e4f36bb46459f590a6f58
---

# [MaterialEditor](MaterialEditor.md).SetShader

## Declaration

```csharp
public void SetShader(Shader shader);
```

## Declaration

```csharp
public void SetShader(Shader newShader,
bool registerUndo);
```

### Parameters

| Parameter | Description |
| --- | --- |
| shader | Shader to set. |
| registerUndo | Should undo be registered. |

### Description

Set the shader of the material.

Automatically handles internal inspector rebuilding.
