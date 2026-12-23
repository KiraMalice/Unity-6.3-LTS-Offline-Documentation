---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.ApplyObjectOverride.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.ApplyObjectOverride.html"
source_sha256: 85e380a523708bbc2ef3766722a7bff267d2dacf30a44826b15ec554b1ff8964
---

# [PrefabUtility](PrefabUtility.md).ApplyObjectOverride

## Declaration

```csharp
public static void ApplyObjectOverride(Object instanceComponentOrGameObject,
string assetPath,
InteractionMode action);
```

### Parameters

| Parameter | Description |
| --- | --- |
| instanceComponentOrGameObject | The object on the Prefab instance to apply. |
| assetPath | The path of the Prefab Asset to apply to. |
| action | The interaction mode for this action. |

### Description

Applies all overridden properties on a Prefab instance component or GameObject to the Prefab Asset at the given asset path.

This method allows you to apply modified property values to an existing Prefab. It mirrors the **Apply** functionality in the Editor, as described in the [Apply overrides to the prefab asset](../Manual/PrefabInstanceOverrides.md#apply-overrides-to-the-prefab-asset) documentation. To use this method, you must first modify one or more property values on an existing Prefab instance.  
  
 If you pass a GameObject as the object parameter, only the overrides on the GameObject itself are applied (such as layer, tag, and static flags); not its components or child GameObjects. If you pass a Component as the object parameter, only the overrides on that Component are applied. To apply all overrides of a Prefab, you can use [PrefabUtility.ApplyPrefabInstance](PrefabUtility.ApplyPrefabInstance.md).  
  
Modified property values on a Prefab instance are a type of [Instance Override](../Manual/PrefabInstanceOverrides.md). The act of applying the modified property values to the Prefab means the modifed values become part of the Prefab Asset, and are no longer overrides.  
  
When applying modified property values to a Prefab Asset, you must supply the asset path as a parameter. This is because there are some situations where there are multiple possible targets to apply the change to. For example, if the property values have been modified on a GameObject that is part of a [nested Prefab](../Manual/NestedPrefabs.md), you may have the choice of applying the change to the inner nested Prefab Asset, or to the outer root Prefab Asset. Therefore, by specifying the asset path, you make it clear to Unity which Prefab Asset the change must be applied to.  
  
For more information, refer to [Override prefab instances](../Manual/PrefabInstanceOverrides.md).  
  
Additional resources: [PrefabUtility.ApplyAddedComponent](PrefabUtility.ApplyAddedComponent.md), [PrefabUtility.ApplyAddedGameObject](PrefabUtility.ApplyAddedGameObject.md), [PrefabUtility.ApplyPropertyOverride](PrefabUtility.ApplyPropertyOverride.md), [PrefabUtility.ApplyRemovedComponent](PrefabUtility.ApplyRemovedComponent.md), [PrefabUtility.ApplyPrefabInstance](PrefabUtility.ApplyPrefabInstance.md), [PrefabUtility.ApplyRemovedGameObject](PrefabUtility.ApplyRemovedGameObject.md).
