---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXExpressionValues.GetVector4.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXExpressionValues.GetVector4.html"
source_sha256: 7bbccd2349a36caf949d93a849748acaab7991eca5d7f7f6127eeda68fd802c6
---

# [VFXExpressionValues](VFX.VFXExpressionValues.md).GetVector4

## Declaration

```csharp
public Vector4 GetVector4(int nameID);
```

## Declaration

```csharp
public Vector4 GetVector4(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

Returns a Vector4 that corresponds to the bound named expression. If this entry is not available, or the type doesn't match, an exception is thrown.
