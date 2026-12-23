---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect.ResetOverride.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect.ResetOverride.html"
source_sha256: 7921099c709624b30940935d52811e35a5fd4c5cefcc88c757679678276495f3
---

# [VisualEffect](VFX.VisualEffect.md).ResetOverride

## Declaration

```csharp
public void ResetOverride(int nameID);
```

## Declaration

```csharp
public void ResetOverride(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |

### Description

Use this method to set the overridden state to false. This restores the default value that the Visual Effect Asset specifies.
