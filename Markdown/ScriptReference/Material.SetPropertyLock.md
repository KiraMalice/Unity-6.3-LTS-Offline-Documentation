---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.SetPropertyLock.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.SetPropertyLock.html"
source_sha256: 1200ead7d54f9dc8914548f1d12bfc4f2fb903146fc7d14c23d34e813d05166a
---

# [Material](Material.md).SetPropertyLock

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public void SetPropertyLock(string name,
bool value);
```

## Declaration

```csharp
public void SetPropertyLock(int nameID,
bool value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | Property name ID, use [Shader.PropertyToID](Shader.PropertyToID.md) to get it. |
| name | Property name, e.g. "\_SrcBlend". |
| value | The desired lock state. |

### Description

Sets the lock state of a property for this material.

If a property is locked by the material, any Material Variant inheriting from this Material will be unable to change the value of the property. Note that this method is Editor-only.  
  
Additional resources: Material.GetPropertyLock, [Material.IsPropertyLockedByAncestor](Material.IsPropertyLockedByAncestor.md).
