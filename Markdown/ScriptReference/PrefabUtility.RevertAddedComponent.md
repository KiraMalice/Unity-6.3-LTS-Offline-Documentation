---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.RevertAddedComponent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.RevertAddedComponent.html"
source_sha256: f081e1e66a03b3ca72f17f087295d7b00b17051748a19c70e50e38a88ecde5fa
---

# [PrefabUtility](PrefabUtility.md).RevertAddedComponent

## Declaration

```csharp
public static void RevertAddedComponent(Component component,
InteractionMode action);
```

### Parameters

| Parameter | Description |
| --- | --- |
| component | The added component on the Prefab instance to revert. |
| action | The interaction mode for this action. |

### Description

Removes this added component on a Prefab instance.

After the revert action, the component no longer exists.
