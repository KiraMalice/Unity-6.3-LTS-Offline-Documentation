---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.IsPropertyOverriden.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.IsPropertyOverriden.html"
source_sha256: 0dc5d711e18dbeb25c4857d6f8f705c2525d6a366871a156b5b844b433cf1f01
---

# [Material](Material.md).IsPropertyOverriden

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public bool IsPropertyOverriden(string name);
```

## Declaration

```csharp
public bool IsPropertyOverriden(int nameID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | Property name ID, use [Shader.PropertyToID](Shader.PropertyToID.md) to get it. |
| name | Property name, e.g. "\_SrcBlend". |

### Returns

**bool**
Returns true if the property you pass in is overriden by this material. Otherwise, returns false.

### Description

Checks whether a property is overriden by this material.

This method is Editor-only.  
  
Additional resources: [Material.ApplyPropertyOverride](Material.ApplyPropertyOverride.md), [Material.RevertPropertyOverride](Material.RevertPropertyOverride.md).
