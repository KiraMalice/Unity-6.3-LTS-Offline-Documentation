---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXExpressionValues.GetFloat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXExpressionValues.GetFloat.html"
source_sha256: e6b603e51042c23c9540fdbd58bf5a2b792ab5ef88bd2b9fd1422d3832016aea
---

# [VFXExpressionValues](VFX.VFXExpressionValues.md).GetFloat

## Declaration

```csharp
public float GetFloat(int nameID);
```

## Declaration

```csharp
public float GetFloat(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

Returns a float that corresponds to the bound named expression. If this entry is not available, or the type doesn't match, an exception is thrown.
