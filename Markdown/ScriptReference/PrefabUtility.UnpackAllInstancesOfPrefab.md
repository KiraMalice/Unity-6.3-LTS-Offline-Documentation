---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.UnpackAllInstancesOfPrefab.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.UnpackAllInstancesOfPrefab.html"
source_sha256: 0da6f24aeede66b4828eed3efdd4f347417b88ec5b076179974fe8d059287c87
---

# [PrefabUtility](PrefabUtility.md).UnpackAllInstancesOfPrefab

## Declaration

```csharp
public static void UnpackAllInstancesOfPrefab(GameObject prefabRoot,
PrefabUnpackMode unpackMode,
InteractionMode action);
```

### Parameters

| Parameter | Description |
| --- | --- |
| prefabRoot | The root GameObject of a Prefab Asset used to find all Prefab instances in open scenes that should be unpacked. |
| unpackMode | Whether to unpack the outermost root or unpack completely. |
| action | The interaction mode to use for this action. |

### Description

Unpacks all instances of a given Prefab Asset root GameObject in all open scenes so that all instances are replaced with the contents of the Prefab Asset while retaining all override values.

The Prefab instances will not be unpacked in closed scenes. This function uses [PrefabUtility.FindAllInstancesOfPrefab](PrefabUtility.FindAllInstancesOfPrefab.md) to determine which instances to unpack and calls [PrefabUtility.UnpackPrefabInstance](PrefabUtility.UnpackPrefabInstance.md) for each instance.  
  
Unpacking throws an ArgumentException if the given object is not the root GameObject of a Prefab Asset.

```csharp
using UnityEditor;
using UnityEngine;

public class Example
{
    public static void UnpackAllInstancesOfPrefab(string prefabPath)
    {
        var prefabAssetRoot = AssetDatabase.LoadMainAssetAtPath(prefabPath) as GameObject;
        if (prefabAssetRoot != null)
        {
            PrefabUtility.UnpackAllInstancesOfPrefab(prefabAssetRoot, PrefabUnpackMode.OutermostRoot, InteractionMode.UserAction);
        }
    }
}
```
