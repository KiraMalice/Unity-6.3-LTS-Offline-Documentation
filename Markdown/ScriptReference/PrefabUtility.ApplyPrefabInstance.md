---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.ApplyPrefabInstance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.ApplyPrefabInstance.html"
source_sha256: 1f83fe38454dfa1106c50bd745ab707222d9a2d551bd037322421ccd2048ddc7
---

# [PrefabUtility](PrefabUtility.md).ApplyPrefabInstance

## Declaration

```csharp
public static void ApplyPrefabInstance(GameObject instanceRoot,
InteractionMode action);
```

### Parameters

| Parameter | Description |
| --- | --- |
| instanceRoot | The root of the given Prefab instance. |
| action | The interaction mode for this action. |

### Description

Applies all overrides on a Prefab instance to its Prefab Asset.

This method allows you to apply the complete modified state of a Prefab instance to its source Prefab Asset, which includes all property overrides, added and removed components, and added child GameObjects (including added child Prefab instances).  
  
It mirrors the functionality of the "Apply All" button in the [overrides menu](../Manual/EditingPrefabViaInstance.md) in the editor. To use this method, you must first modify an existing Prefab instance in some way, such as modifying properties, or adding or removing GameObjects or components.  
  
Modifications to a Prefab instance that have not been applied are called [instance overrides](../Manual/PrefabInstanceOverrides.md). The act of applying the modifications means the modifications become part of the Prefab Asset, and are no longer overrides.  
  
When applying all modifications to a Prefab Asset using this method to nested Prefabs or Prefab variants, the changes are always applied to the outermost Prefab. To apply changes to inner Prefabs, you can use the other methods such as [PrefabUtility.ApplyAddedComponent](PrefabUtility.ApplyAddedComponent.md), [PrefabUtility.ApplyAddedGameObject](PrefabUtility.ApplyAddedGameObject.md), [PrefabUtility.ApplyRemovedComponent](PrefabUtility.ApplyRemovedComponent.md), [PrefabUtility.ApplyRemovedGameObject](PrefabUtility.ApplyRemovedGameObject.md) and [PrefabUtility.ApplyObjectOverride](PrefabUtility.ApplyObjectOverride.md).  
  
The Transform position and rotation of a root GameObject in a Prefab instance cannot be applied, nor can other [default override](PrefabUtility.IsDefaultOverride.md) properties.  
  
You can read more in the user manual about [modifying and applying changes to Prefab instances](../Manual/EditingPrefabViaInstance.md).  
  
Additional resources: [PrefabUtility.ApplyPrefabInstances](PrefabUtility.ApplyPrefabInstances.md), [PrefabUtility.ApplyAddedComponent](PrefabUtility.ApplyAddedComponent.md), [PrefabUtility.ApplyAddedGameObject](PrefabUtility.ApplyAddedGameObject.md), [PrefabUtility.ApplyObjectOverride](PrefabUtility.ApplyObjectOverride.md), [PrefabUtility.ApplyPropertyOverride](PrefabUtility.ApplyPropertyOverride.md), [PrefabUtility.ApplyRemovedComponent](PrefabUtility.ApplyRemovedComponent.md), [PrefabUtility.ApplyRemovedGameObject](PrefabUtility.ApplyRemovedGameObject.md).
