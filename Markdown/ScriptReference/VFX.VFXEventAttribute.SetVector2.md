---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXEventAttribute.SetVector2.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXEventAttribute.SetVector2.html"
source_sha256: ff404cda988b0e2d7b142802dba051c31762fa000436a755f8da73836926e4bb
---

# [VFXEventAttribute](VFX.VFXEventAttribute.md).SetVector2

## Declaration

```csharp
public void SetVector2(int nameID,
Vector2 v);
```

## Declaration

```csharp
public void SetVector2(string name,
Vector2 v);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |
| v | The new Vector2 value. |

### Description

Use this method to set the value of a Vector2 with the name you pass in.
