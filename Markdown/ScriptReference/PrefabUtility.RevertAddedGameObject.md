---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.RevertAddedGameObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.RevertAddedGameObject.html"
source_sha256: 150c0e77cbf7c040ac39fe648688f6cde25eaf15dabf7425429d88d19e6c0741
---

# [PrefabUtility](PrefabUtility.md).RevertAddedGameObject

## Declaration

```csharp
public static void RevertAddedGameObject(GameObject gameObject,
InteractionMode action);
```

### Parameters

| Parameter | Description |
| --- | --- |
| action | The interaction mode for this action. |
| gameObject | The added GameObject on the Prefab instance to revert. |

### Description

Removes this added GameObject from a Prefab instance.

After the revert action, the GameObject and its children no longer exist.  
  
This method also works if the added child GameObject is a Prefab instance.
