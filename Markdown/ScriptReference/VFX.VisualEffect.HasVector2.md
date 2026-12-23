---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect.HasVector2.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect.HasVector2.html"
source_sha256: eb1362332c02eea6831f880db1e5cddab3009e470227070cdac33ccd1c6c54f2
---

# [VisualEffect](VFX.VisualEffect.md).HasVector2

## Declaration

```csharp
public bool HasVector2(int nameID);
```

## Declaration

```csharp
public bool HasVector2(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |

### Description

Checks if the Visual Effect can override a Vector2 with the name you pass in.
