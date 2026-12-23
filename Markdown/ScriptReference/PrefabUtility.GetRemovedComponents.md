---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.GetRemovedComponents.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.GetRemovedComponents.html"
source_sha256: 3f36f9d658836cb0339413b7f62f7a2f86c333dcae59e979d3a11fd6bfba58a6
---

# [PrefabUtility](PrefabUtility.md).GetRemovedComponents

## Declaration

```csharp
public static List<RemovedComponent> GetRemovedComponents(GameObject prefabInstance);
```

### Parameters

| Parameter | Description |
| --- | --- |
| prefabInstance | The Prefab instance to get information about. |

### Returns

**List<RemovedComponent>**
List of objects with information about removed components.

### Description

Returns a list of objects with information about removed component overrides on the Prefab instance.
