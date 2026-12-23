---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.RevertObjectOverride.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.RevertObjectOverride.html"
source_sha256: 607e876adcc7c9377e55226b278b9c91befeee8eae1648a20254394b590d275a
---

# [PrefabUtility](PrefabUtility.md).RevertObjectOverride

## Declaration

```csharp
public static void RevertObjectOverride(Object instanceComponentOrGameObject,
InteractionMode action);
```

### Parameters

| Parameter | Description |
| --- | --- |
| action | The interaction mode for this action. |
| instanceComponentOrGameObject | The object on the Prefab instance to revert. |

### Description

Reverts all overridden properties on a Prefab instance component or GameObject.

If the specified object is a GameObject, only the overrides on the GameObject itself are reverted; not its components or child GameObjects.  
  
After the `action` is applied, the properties of the object on the Prefab instance are no longer marked as overrides and now reflect the values of the Prefab Asset.  
  
The Transform position and rotation of a root GameObject in a Prefab instance cannot be reverted, nor can other [default override](PrefabUtility.IsDefaultOverride.md) properties.
