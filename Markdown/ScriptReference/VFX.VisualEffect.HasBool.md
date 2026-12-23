---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect.HasBool.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect.HasBool.html"
source_sha256: 37f6f27e302cf3baeffdb0b5152692b52855ebf217e5fe761854b4477f5ebbb7
---

# [VisualEffect](VFX.VisualEffect.md).HasBool

## Declaration

```csharp
public bool HasBool(int nameID);
```

## Declaration

```csharp
public bool HasBool(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |

### Description

Checks if the Visual Effect can override a bool with the name you pass in.
