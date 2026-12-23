---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.GetObjectOverrides.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.GetObjectOverrides.html"
source_sha256: 86b45218c8f36781699e0d846249ac5b97b5094aa8d4c7832bfa745dbfbe8687
---

# [PrefabUtility](PrefabUtility.md).GetObjectOverrides

## Declaration

```csharp
public static List<ObjectOverride> GetObjectOverrides(GameObject prefabInstance,
bool includeDefaultOverrides);
```

### Parameters

| Parameter | Description |
| --- | --- |
| prefabInstance | The Prefab instance to get information about. |
| includeDefaultOverrides | If true, components will also be included even if they only contain overrides that are [default overrides](PrefabUtility.IsDefaultOverride.md). False by default. |

### Returns

**List<ObjectOverride>**
List of objects with information about object overrides.

### Description

Retrieves a list of objects with information about object overrides on the Prefab instance.

If includeDefaultOverrides is true, components will also be included even if they only contain overrides that are [default overrides](PrefabUtility.IsDefaultOverride.md). This parameter is false by default.  
  
Additional resources: [ObjectOverride](SceneManagement.ObjectOverride.md)
