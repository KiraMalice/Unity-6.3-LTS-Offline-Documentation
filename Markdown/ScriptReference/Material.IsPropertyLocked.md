---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.IsPropertyLocked.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.IsPropertyLocked.html"
source_sha256: c8e5af55f358d37b26aebb30df2e54191934c59f81f3d3b95d74c2ca826d112f
---

# [Material](Material.md).IsPropertyLocked

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public bool IsPropertyLocked(string name);
```

## Declaration

```csharp
public bool IsPropertyLocked(int nameID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | Property name ID, use [Shader.PropertyToID](Shader.PropertyToID.md) to get it. |
| name | Property name, e.g. "\_SrcBlend". |

### Returns

**bool**
Returns true if the property you pass in is locked by this material. Otherwise, returns false.

### Description

Checks whether a property is locked by this material.

If a property is locked by the material, any Material Variant inheriting from this Material will be unable to change the value of the property.
If a children material overrides a locked value, the override is stored in the children but won't have any effect until the property is unlocked.  
  
Note that this method is Editor-only.  
  
Additional resources: [Material.SetPropertyLock](Material.SetPropertyLock.md).
