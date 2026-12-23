---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXExpressionValues.GetTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXExpressionValues.GetTexture.html"
source_sha256: db310a20145ecf8a4cbbc3da9d8838a688cc0b6b6bdd60ea013a1d7be6018646
---

# [VFXExpressionValues](VFX.VFXExpressionValues.md).GetTexture

## Declaration

```csharp
public Texture GetTexture(int nameID);
```

## Declaration

```csharp
public Texture GetTexture(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

Returns a texture that corresponds to the bound named expression. If this entry is not available, or the type doesn't match, an exception is thrown.
