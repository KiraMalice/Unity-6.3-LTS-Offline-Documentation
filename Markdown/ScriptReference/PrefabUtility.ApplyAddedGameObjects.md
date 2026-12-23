---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.ApplyAddedGameObjects.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.ApplyAddedGameObjects.html"
source_sha256: e108f1cc5f219087c97a38be15e8df81d9e7c582455212531f93776113c06114
---

# [PrefabUtility](PrefabUtility.md).ApplyAddedGameObjects

## Declaration

```csharp
public static void ApplyAddedGameObjects(GameObject[] gameObjects,
string assetPath,
InteractionMode action);
```

### Parameters

| Parameter | Description |
| --- | --- |
| gameObjects | The added GameObjects on the Prefab instance to apply. |
| assetPath | The path of the Prefab Asset to apply to. |
| action | The interaction mode for this action. |

### Description

Applies the added GameObjects to the Prefab Asset at the given asset path.

This method allows you to apply added GameObjects to an existing Prefab. It mirrors the **Apply** functionality in the Editor, as described in the [Apply overrides to the prefab asset](../Manual/PrefabInstanceOverrides.md#apply-overrides-to-the-prefab-asset) documentation. To use this method, you must first add the GameObjects to an existing Prefab instance.  
  
An added GameObject is a type of [Instance Override](../Manual/PrefabInstanceOverrides.md). The act of applying added GameObjects to the Prefab means they will become part of the Prefab Asset, and will no longer be overrides on the Prefab instance.  
  
When applying added GameObjects to a Prefab Asset, you must supply the asset path as a parameter. This is because there are some situations where there are multiple possible targets to apply the change to. For example, if added GameObjects have been added to a GameObject that is part of a [nested Prefab](../Manual/NestedPrefabs.md), you may have the choice of applying the changes to the inner nested Prefab Asset, or to the outer root Prefab Asset. Therefore, by specifying the asset path, you make it clear to Unity which Prefab Asset the change must be applied to.  
  
For more information, refer to [Override prefab instances](../Manual/PrefabInstanceOverrides.md).  
  
Additional resources: [PrefabUtility.ApplyAddedGameObject](PrefabUtility.ApplyAddedGameObject.md), [PrefabUtility.ApplyAddedComponent](PrefabUtility.ApplyAddedComponent.md), [PrefabUtility.ApplyObjectOverride](PrefabUtility.ApplyObjectOverride.md), [PrefabUtility.ApplyPropertyOverride](PrefabUtility.ApplyPropertyOverride.md), [PrefabUtility.ApplyRemovedComponent](PrefabUtility.ApplyRemovedComponent.md), [PrefabUtility.ApplyPrefabInstance](PrefabUtility.ApplyPrefabInstance.md).
