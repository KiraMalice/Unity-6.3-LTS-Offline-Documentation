---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.ApplyAddedComponent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.ApplyAddedComponent.html"
source_sha256: ab49075b29f4a3a4094abca56f8693ba5aa21eb8206e5e4d67f027abe7026328
---

# [PrefabUtility](PrefabUtility.md).ApplyAddedComponent

## Declaration

```csharp
public static void ApplyAddedComponent(Component component,
string assetPath,
InteractionMode action);
```

### Parameters

| Parameter | Description |
| --- | --- |
| action | The interaction mode for this action. |
| assetPath | The path of the Prefab Asset to apply to. |
| component | The added component on the Prefab instance to apply. |

### Description

Applies the added component to the Prefab Asset at the given asset path.

This method allows you to apply an added component to an existing prefab. It mirrors the **Apply** functionality in the Editor, as described in the [Apply overrides to the prefab asset](../Manual/PrefabInstanceOverrides.md#apply-overrides-to-the-prefab-asset) documentation. To use this method, you must first add a component to an existing prefab instance.  
  
An added component is a type of [Instance Override](../Manual/PrefabInstanceOverrides.md). The act of applying the added component to the prefab means the component becomes part of the prefab asset, and is no longer an override on the prefab instance.  
  
You must provide the asset path because nested prefabs might offer multiple targets for applying changes. For example, a component added to a GameObject in a [nested Prefab](../Manual/NestedPrefabs.md) could be applied to either the inner nested prefab asset or the outer root prefab asset. The asset path specifies which prefab asset receives the change.  
  
To get the asset path of the prefab that contains the component, use [PrefabUtility.GetPrefabAssetPathOfNearestInstanceRoot](PrefabUtility.GetPrefabAssetPathOfNearestInstanceRoot.md). This method returns the path to the prefab asset file that corresponds to the nearest prefab instance root in the Hierarchy.  
  
For more information, refer to [Override prefab instances](../Manual/PrefabInstanceOverrides.md).  
  
Additional resources: [PrefabUtility.ApplyAddedGameObject](PrefabUtility.ApplyAddedGameObject.md), [PrefabUtility.ApplyObjectOverride](PrefabUtility.ApplyObjectOverride.md), [PrefabUtility.ApplyPropertyOverride](PrefabUtility.ApplyPropertyOverride.md), [PrefabUtility.ApplyRemovedComponent](PrefabUtility.ApplyRemovedComponent.md), [PrefabUtility.ApplyPrefabInstance](PrefabUtility.ApplyPrefabInstance.md), [PrefabUtility.ApplyRemovedGameObject](PrefabUtility.ApplyRemovedGameObject.md).
