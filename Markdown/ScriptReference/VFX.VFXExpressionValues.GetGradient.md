---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXExpressionValues.GetGradient.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXExpressionValues.GetGradient.html"
source_sha256: bd4f797865c7c7cfd19e73dc9dce8559026a154081eba27977e857255fecf3b6
---

# [VFXExpressionValues](VFX.VFXExpressionValues.md).GetGradient

## Declaration

```csharp
public Gradient GetGradient(int nameID);
```

## Declaration

```csharp
public Gradient GetGradient(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

Returns a gradient that corresponds to the bound named expression. If this entry is not available, or the type doesn't match, an exception is thrown.
