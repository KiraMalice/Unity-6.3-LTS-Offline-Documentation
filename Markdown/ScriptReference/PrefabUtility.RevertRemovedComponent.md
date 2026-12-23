---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.RevertRemovedComponent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.RevertRemovedComponent.html"
source_sha256: 0bdd25953b2d03cb2e40f7c07363ad7cc488814c444be0fe1f5c799cc862220b
---

# [PrefabUtility](PrefabUtility.md).RevertRemovedComponent

## Declaration

```csharp
public static void RevertRemovedComponent(GameObject instanceGameObject,
Component assetComponent,
InteractionMode action);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assetComponent | The removed component on the Prefab instance to revert. |
| action | The interaction mode for this action. |
| instanceGameObject | The GameObject on the Prefab instance which the component has been removed from. |

### Description

Adds this removed component back on the Prefab instance.

After the revert action, the component exists on the Prefab instance again.
