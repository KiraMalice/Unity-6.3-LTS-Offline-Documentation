---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXExpressionValues.GetMatrix4x4.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXExpressionValues.GetMatrix4x4.html"
source_sha256: 7327d94bfbd720964b810fcc7e52a5ce9b0f1dafd3c1acf7483824e86e0cc1dc
---

# [VFXExpressionValues](VFX.VFXExpressionValues.md).GetMatrix4x4

## Declaration

```csharp
public Matrix4x4 GetMatrix4x4(int nameID);
```

## Declaration

```csharp
public Matrix4x4 GetMatrix4x4(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

Returns a Matrix4 that corresponds to the bound named expression. If this entry is not available, or the type doesn't match, an exception is thrown.
