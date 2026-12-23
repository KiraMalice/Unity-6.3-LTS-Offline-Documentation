---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect.SetTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect.SetTexture.html"
source_sha256: b4e97c9fa9dbe34a4b0774044fa7bb6d26b15dad075f4a190a17382d93fce5f6
---

# [VisualEffect](VFX.VisualEffect.md).SetTexture

## Declaration

```csharp
public void SetTexture(int nameID,
Texture t);
```

## Declaration

```csharp
public void SetTexture(string name,
Texture t);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |
| t | The new texture value. |

### Description

Sets the value of a named texture property.

Automatically changes overridden state for this property to true.
If the provided texture dimension doesn't correspond to the expected dimension, this function can log an error. If that happens, this assignment is ignored.
