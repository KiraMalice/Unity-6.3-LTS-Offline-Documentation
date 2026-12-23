---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.ApplyAddedGameObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.ApplyAddedGameObject.html"
source_sha256: 232808c72a5000890f9ac582bd76d80416780cc241082b5c5487525ffb47068c
---

# [PrefabUtility](PrefabUtility.md).ApplyAddedGameObject

## Declaration

```csharp
public static void ApplyAddedGameObject(GameObject gameObject,
string assetPath,
InteractionMode action);
```

### Parameters

| Parameter | Description |
| --- | --- |
| gameObject | The added GameObject on the Prefab instance to apply. |
| assetPath | The path of the Prefab Asset to apply to. |
| action | The interaction mode for this action. |

### Description

Applies the added GameObject to the Prefab Asset at the given asset path.

This method allows you to apply an added GameObject to an existing Prefab. It mirrors the **Apply** functionality in the Editor, as described in the [Apply overrides to the prefab asset](../Manual/PrefabInstanceOverrides.md#apply-overrides-to-the-prefab-asset) documentation. To use this method, you must first add a GameObject to an existing Prefab instance.  
  
An added GameObject is a type of [Instance Override](../Manual/PrefabInstanceOverrides.md). The act of applying the added GameObject to the Prefab means the GameObject becomes part of the Prefab Asset, and is no longer an override on the Prefab instance.  
  
When applying an added GameObject to a Prefab Asset, you must supply the asset path as a parameter. This is because there are some situations where there are multiple possible targets to apply the change to. For example, if the added GameObject has been added to a GameObject that is part of a [nested Prefab](../Manual/NestedPrefabs.md), you may have the choice of applying the change to the inner nested Prefab Asset, or to the outer root Prefab Asset. Therefore, by specifying the asset path, you make it clear to Unity which Prefab Asset the change must be applied to.  
  
For more information, refer to [Override prefab instances](../Manual/PrefabInstanceOverrides.md).  
  
Additional resources: [PrefabUtility.ApplyAddedComponent](PrefabUtility.ApplyAddedComponent.md), [PrefabUtility.ApplyObjectOverride](PrefabUtility.ApplyObjectOverride.md), [PrefabUtility.ApplyPropertyOverride](PrefabUtility.ApplyPropertyOverride.md), [PrefabUtility.ApplyRemovedComponent](PrefabUtility.ApplyRemovedComponent.md), [PrefabUtility.ApplyPrefabInstance](PrefabUtility.ApplyPrefabInstance.md), [PrefabUtility.ApplyRemovedGameObject](PrefabUtility.ApplyRemovedGameObject.md).
