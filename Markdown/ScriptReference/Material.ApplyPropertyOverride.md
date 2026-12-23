---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.ApplyPropertyOverride.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.ApplyPropertyOverride.html"
source_sha256: d6305d7f7e6644348d701ff28a9633b575f76753e028f4278785a70fc05e1cad
---

# [Material](Material.md).ApplyPropertyOverride

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public void ApplyPropertyOverride(Material destination,
string name,
bool recordUndo);
```

## Declaration

```csharp
public void ApplyPropertyOverride(Material destination,
int nameID,
bool recordUndo);
```

### Parameters

| Parameter | Description |
| --- | --- |
| destination | The Material to which the Editor applies the override. |
| nameID | Property name ID, use [Shader.PropertyToID](Shader.PropertyToID.md) to get it. |
| name | Property name, e.g. "\_SrcBlend". |
| recordUndo | Wheter the editor should record an undo operation for this action. |

### Description

Applies an override associated with a Material Variant to a target.

Sets the value of a property of this Material on a destination Material. The destination material must be an ancestor of this Material.
After you apply an override, the Editor no longer marks the associated Property as overriden, and discards any change of the property on ancestors of this Material up to the destination Material. Note that this method is Editor-only.  
  
Additional resources: [Material.IsChildOf](Material.IsChildOf.md), [Material.IsPropertyOverriden](Material.IsPropertyOverriden.md), [Material.RevertPropertyOverride](Material.RevertPropertyOverride.md).
