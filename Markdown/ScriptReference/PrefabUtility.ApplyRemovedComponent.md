---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.ApplyRemovedComponent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.ApplyRemovedComponent.html"
source_sha256: 278828a9c7f02b9163896ac3d85de776816445ffd5c3104b683201ee8633da94
---

# [PrefabUtility](PrefabUtility.md).ApplyRemovedComponent

## Declaration

```csharp
public static void ApplyRemovedComponent(GameObject instanceGameObject,
Component assetComponent,
InteractionMode action);
```

### Parameters

| Parameter | Description |
| --- | --- |
| instanceGameObject | The GameObject on the Prefab instance which the component has been removed from. |
| assetComponent | The component on the Prefab Asset corresponding to the removed component on the instance. |
| action | The interaction mode for this action. |

### Description

Removes the component from the Prefab Asset which has the component on it.

When a component is removed from a Prefab instance, that modification is a type of [Instance Override](../Manual/PrefabInstanceOverrides.md). The act of applying the change (the removal of the component) to the Prefab means the component is removed from the Prefab Asset itself, and is no longer an override on the Prefab instance.  
  
This method allows you to apply a "removed component" change to an existing Prefab. It mirrors the **Apply** functionality in the Editor, as described in the [Apply overrides to the prefab asset](../Manual/PrefabInstanceOverrides.md#apply-overrides-to-the-prefab-asset) documentation. To use this method, you must first remove a component from an existing Prefab instance.  
  
For more information, refer to [Override prefab instances](../Manual/PrefabInstanceOverrides.md).  
  
Additional resources: [PrefabUtility.ApplyAddedComponent](PrefabUtility.ApplyAddedComponent.md), [PrefabUtility.ApplyAddedGameObject](PrefabUtility.ApplyAddedGameObject.md), [PrefabUtility.ApplyObjectOverride](PrefabUtility.ApplyObjectOverride.md), [PrefabUtility.ApplyPropertyOverride](PrefabUtility.ApplyPropertyOverride.md), [PrefabUtility.ApplyPrefabInstance](PrefabUtility.ApplyPrefabInstance.md), [PrefabUtility.ApplyRemovedGameObject](PrefabUtility.ApplyRemovedGameObject.md).
