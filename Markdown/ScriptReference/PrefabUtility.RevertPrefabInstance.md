---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.RevertPrefabInstance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.RevertPrefabInstance.html"
source_sha256: 0146ba76c76569f36626b574a1db02450499d0de6975e6946a844f14d1a57a91
---

# [PrefabUtility](PrefabUtility.md).RevertPrefabInstance

## Declaration

```csharp
Obsolete 


public static bool RevertPrefabInstance(GameObject go);
```

## Declaration

```csharp
public static void RevertPrefabInstance(GameObject instanceRoot,
InteractionMode action);
```

### Parameters

| Parameter | Description |
| --- | --- |
| instanceRoot | The root of the Prefab instance. |
| action | The interaction mode for this action. |

### Description

Reverts all overrides on a Prefab instance.

This reverts all property overrides, added and removed components, and added child GameObjects (including added child Prefab instances).  
  
The Transform position and rotation of a root GameObject in a Prefab instance is not cleared, nor are other [default override](PrefabUtility.IsDefaultOverride.md) properties.
