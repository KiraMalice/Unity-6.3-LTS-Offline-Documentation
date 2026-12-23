---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXExpressionValues.GetVector2.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXExpressionValues.GetVector2.html"
source_sha256: 31e420b6cf0a18df3a5415d9e210de7129bf6dda63d018bc09c64ef61d170402
---

# [VFXExpressionValues](VFX.VFXExpressionValues.md).GetVector2

## Declaration

```csharp
public Vector2 GetVector2(int nameID);
```

## Declaration

```csharp
public Vector2 GetVector2(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

Returns a Vector2 that corresponds to the bound named expression. If this entry is not available, or the type doesn't match, an exception is thrown.
