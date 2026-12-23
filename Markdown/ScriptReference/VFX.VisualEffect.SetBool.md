---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect.SetBool.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect.SetBool.html"
source_sha256: 86076b95f14bd64f905def6ad8ff12e877531de02ac7536095a96ae9bb32356a
---

# [VisualEffect](VFX.VisualEffect.md).SetBool

## Declaration

```csharp
public void SetBool(int nameID,
bool b);
```

## Declaration

```csharp
public void SetBool(string name,
bool b);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |
| b | The new boolean value. |

### Description

Sets the value of a named bool property.

Automatically changes overridden state for this property to true.
