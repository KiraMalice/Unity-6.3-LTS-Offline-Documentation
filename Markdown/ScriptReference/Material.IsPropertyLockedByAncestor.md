---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.IsPropertyLockedByAncestor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.IsPropertyLockedByAncestor.html"
source_sha256: aed2760384288499d7cf6255035bd5280f04fe1cee59fe233ecb3f90de354f06
---

# [Material](Material.md).IsPropertyLockedByAncestor

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public bool IsPropertyLockedByAncestor(string name);
```

## Declaration

```csharp
public bool IsPropertyLockedByAncestor(int nameID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | Property name ID, use [Shader.PropertyToID](Shader.PropertyToID.md) to get it. |
| name | Property name, e.g. "\_SrcBlend". |

### Returns

**bool**
Returns true if the property you pass in is locked by any of ancestor of this material. Otherwise, returns false.

### Description

Checks whether a property is locked by any of ancestor of this material.

If a property is locked by an ancestor of the material, any change to the property on this Material will not have any effect until the property is unlocked by the ancestor. Note that this method is Editor-only.  
  
Additional resources: [Material.SetPropertyLock](Material.SetPropertyLock.md).
