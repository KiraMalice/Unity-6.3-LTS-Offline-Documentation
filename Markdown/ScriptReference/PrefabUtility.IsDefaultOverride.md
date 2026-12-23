---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.IsDefaultOverride.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.IsDefaultOverride.html"
source_sha256: b6eb465b695dc5667b8553aaff47490406f44db1943ec5ac7220ee0140ebdafe
---

# [PrefabUtility](PrefabUtility.md).IsDefaultOverride

## Declaration

```csharp
public static bool IsDefaultOverride(PropertyModification modification);
```

### Parameters

| Parameter | Description |
| --- | --- |
| modification | The modification for the property in question. |

### Returns

**bool**
True if the property is a default override.

### Description

Returns true if the given modification is considered a [default override](PrefabUtility.IsDefaultOverride.md).

Certain properties on the root GameObject of a Prefab instance are considered default overrides. These are overridden by default and are usually rarely applied or reverted. Most apply and revert operations will ignore default overrides.  
  
The default overrides are:  
  
Root GameObject
- name  
  
Root Transform
- localPosition
- localRotation
- localEulerAnglesHint (internal property)
- rootOrder (internal property)  
  
Root RectTransform
- same properties as in Transform
- anchoredPosition
- sizeDelta
- anchorMin
- anchorMax
- pivot  
  
These properties are default overrides in order to prevent common mistakes when applying or reverting an entire Prefab instance. Typically, you will not want the position and rotation of a Prefab instance to get updates from the position and rotation of the Prefab Asset itself. Most of the other properties that are default overrides are similar in nature in that they relate to the basic alignment of the instance.  
  
Using Apply All or Revert All on a Prefab instance will not affect default overrides. The only way to apply or revert a default override is to use the context menu for the property itself. This corresponds to the methods [PrefabUtility.ApplyPropertyOverride](PrefabUtility.ApplyPropertyOverride.md) and [PrefabUtility.RevertPropertyOverride](PrefabUtility.RevertPropertyOverride.md).  
  
Since they are not affected by most apply and revert operations, default overrides that are overridden don't get a blue margin in the Inspector like other overridden properties do. They also don’t show up as overrides in the Overrides dropdown. They are however bold when overridden in order to make it possible to tell of they are overridden or not.  
  
Default overrides only exists for the root GameObject (and its Transform/RectTransform) in an outermost prefab instance. This includes outermost prefab instances inside other prefabs, like in prefab editing mode.
