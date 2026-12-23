---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.GetAddedComponents.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.GetAddedComponents.html"
source_sha256: 93c094a16baea6524b2010080ae382fd03f423248b771512ff1376a5f77933d1
---

# [PrefabUtility](PrefabUtility.md).GetAddedComponents

## Declaration

```csharp
public static List<AddedComponent> GetAddedComponents(GameObject prefabInstance);
```

### Parameters

| Parameter | Description |
| --- | --- |
| prefabInstance | The Prefab instance to get information about. |

### Returns

**List<AddedComponent>**
List of objects with information about added components.

### Description

Retrieves a list of PrefabUtility.AddedComponent objects which contain information about added component overrides on the Prefab instance.
