---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXExpressionValues.GetUInt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXExpressionValues.GetUInt.html"
source_sha256: c7743776432c91d70c52785324df4341635cedc8c86d44821807d98d933421dd
---

# [VFXExpressionValues](VFX.VFXExpressionValues.md).GetUInt

## Declaration

```csharp
public uint GetUInt(int nameID);
```

## Declaration

```csharp
public uint GetUInt(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

Returns an unsigned integer that corresponds to the bound named expression. If this entry is not available, or the type doesn't match, an exception is thrown.
