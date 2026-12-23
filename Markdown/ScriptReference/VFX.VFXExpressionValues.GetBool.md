---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXExpressionValues.GetBool.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXExpressionValues.GetBool.html"
source_sha256: 0250e425302910c6ab8c901c751575680b37121a647fc04460b03c6ba73bbb88
---

# [VFXExpressionValues](VFX.VFXExpressionValues.md).GetBool

## Declaration

```csharp
public bool GetBool(int nameID);
```

## Declaration

```csharp
public bool GetBool(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

Returns a boolean that corresponds to the bound named expression. If this entry is not available, or the type doesn't match, an exception is thrown.
