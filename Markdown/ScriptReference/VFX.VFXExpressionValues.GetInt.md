---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXExpressionValues.GetInt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXExpressionValues.GetInt.html"
source_sha256: cf0980eb5d99a5c85b766b480aee790028c9d4c37b7a6a90b1b99699af172343
---

# [VFXExpressionValues](VFX.VFXExpressionValues.md).GetInt

## Declaration

```csharp
public int GetInt(int nameID);
```

## Declaration

```csharp
public int GetInt(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

Returns an integer that corresponds to the bound named expression. IF this entry is not available, or the type doesn't match, an exception is thrown.
