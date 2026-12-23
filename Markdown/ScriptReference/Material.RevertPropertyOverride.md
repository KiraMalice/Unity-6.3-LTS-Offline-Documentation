---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.RevertPropertyOverride.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.RevertPropertyOverride.html"
source_sha256: 6d899bb21c88ad529514eb47676aaf9d94ddc66a34555fee588f682f985e1527
---

# [Material](Material.md).RevertPropertyOverride

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public void RevertPropertyOverride(string name);
```

## Declaration

```csharp
public void RevertPropertyOverride(int nameID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | Property name ID, use [Shader.PropertyToID](Shader.PropertyToID.md) to get it. |
| name | Property name, e.g. "\_SrcBlend". |

### Description

Removes the override on a property.

After the Editor reverts a Property override, it no longer marks that Property as overriden. That Property now inherits its value from the parent. Note that this method is Editor-only.  
  
Additional resources: [Material.IsPropertyOverriden](Material.IsPropertyOverriden.md), [Material.ApplyPropertyOverride](Material.ApplyPropertyOverride.md).
