---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXExpressionValues.GetVector3.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXExpressionValues.GetVector3.html"
source_sha256: 040decaccab657bcaee723ebab97332df091fa04d88f9eaa47ee8525c3c6dfa5
---

# [VFXExpressionValues](VFX.VFXExpressionValues.md).GetVector3

## Declaration

```csharp
public Vector3 GetVector3(int nameID);
```

## Declaration

```csharp
public Vector3 GetVector3(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

Returns a Vector3 that corresponds to the bound named expression. If this entry is not available, or the type doesn't match, an exception is thrown.
