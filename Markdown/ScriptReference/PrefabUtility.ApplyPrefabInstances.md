---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.ApplyPrefabInstances.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.ApplyPrefabInstances.html"
source_sha256: 4445a346f3ad0129facd54a810db47b13c96a61cf8e7428656672ff53b01bf81
---

# [PrefabUtility](PrefabUtility.md).ApplyPrefabInstances

## Declaration

```csharp
public static void ApplyPrefabInstances(GameObject[] instanceRoots,
InteractionMode action);
```

### Parameters

| Parameter | Description |
| --- | --- |
| instanceRoots | The roots of the given Prefab instances. |
| action | The interaction mode for this action. |

### Description

Applies all overrides from a list of Prefab instances to their Prefab Assets.

This method allows you to apply the complete modified state of Prefab instances to their source Prefab Assets, which includes all property overrides, added and removed components, and added child GameObjects (including added child Prefab instances).  
  
It mirrors the functionality of the "Apply All" button in the [overrides menu](../Manual/EditingPrefabViaInstance.md) in the editor. To use this method, you must first modify an existing Prefab instance in some way, such as modifying properties, or adding or removing GameObjects or components.  
  
Modifications to a Prefab instance that have not been applied are called [instance overrides](../Manual/PrefabInstanceOverrides.md). The act of applying the modifications means the modifications become part of the Prefab Asset, and are no longer overrides.  
  
When applying all modifications to a Prefab Asset using this method to nested Prefabs or Prefab variants, the changes are always applied to the outermost Prefab. To apply changes to inner Prefabs, you can use the other methods such as [PrefabUtility.ApplyAddedComponent](PrefabUtility.ApplyAddedComponent.md), [PrefabUtility.ApplyAddedGameObject](PrefabUtility.ApplyAddedGameObject.md), [PrefabUtility.ApplyRemovedComponent](PrefabUtility.ApplyRemovedComponent.md), [PrefabUtility.ApplyRemovedGameObject](PrefabUtility.ApplyRemovedGameObject.md) and [PrefabUtility.ApplyObjectOverride](PrefabUtility.ApplyObjectOverride.md).  
  
The Transform position and rotation of a root GameObject in a Prefab instance cannot be applied, nor can other [default override](PrefabUtility.IsDefaultOverride.md) properties.  
  
You can read more in the user manual about [modifying and applying changes to Prefab instances](../Manual/EditingPrefabViaInstance.md).  
  
Additional resources: [PrefabUtility.ApplyPrefabInstance](PrefabUtility.ApplyPrefabInstance.md), [PrefabUtility.ApplyAddedComponent](PrefabUtility.ApplyAddedComponent.md), [PrefabUtility.ApplyAddedGameObject](PrefabUtility.ApplyAddedGameObject.md), [PrefabUtility.ApplyObjectOverride](PrefabUtility.ApplyObjectOverride.md), [PrefabUtility.ApplyPropertyOverride](PrefabUtility.ApplyPropertyOverride.md), [PrefabUtility.ApplyRemovedComponent](PrefabUtility.ApplyRemovedComponent.md), [PrefabUtility.ApplyRemovedGameObject](PrefabUtility.ApplyRemovedGameObject.md).
