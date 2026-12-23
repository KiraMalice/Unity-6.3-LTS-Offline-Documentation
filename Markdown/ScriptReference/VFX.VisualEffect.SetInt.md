---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect.SetInt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect.SetInt.html"
source_sha256: 525797617ae2d050cb9e45808aa7002f25b7f3078d9c0dc29082cde2aea7577b
---

# [VisualEffect](VFX.VisualEffect.md).SetInt

## Declaration

```csharp
public void SetInt(int nameID,
int i);
```

## Declaration

```csharp
public void SetInt(string name,
int i);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |
| i | The new integer value. |

### Description

Sets the value of a named integer property.

Automatically changes overridden state for this property to true.
