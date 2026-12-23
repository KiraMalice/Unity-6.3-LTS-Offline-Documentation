---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect.HasSystem.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect.HasSystem.html"
source_sha256: 978f884daf117670f07f28b7edeaf44d391ec7e4b7080e25c2101f099898826e
---

# [VisualEffect](VFX.VisualEffect.md).HasSystem

## Declaration

```csharp
public bool HasSystem(int nameID);
```

## Declaration

```csharp
public bool HasSystem(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The system ID. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |

### Returns

**bool**
true if the VisualEffect has the system you pass in. Returns false otherwise.

### Description

Use this function to determine if the VisualEffect has the system you pass in.
