---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.FindAllInstancesOfPrefab.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.FindAllInstancesOfPrefab.html"
source_sha256: 2b85c9c8d50b5757c4dc81dc3a19764bc01d8515af1a0f571e16354afc90bb1d
---

# [PrefabUtility](PrefabUtility.md).FindAllInstancesOfPrefab

## Declaration

```csharp
public static GameObject[] FindAllInstancesOfPrefab(GameObject prefabRoot);
```

## Declaration

```csharp
public static GameObject[] FindAllInstancesOfPrefab(GameObject prefabRoot,
SceneManagement.Scene scene);
```

### Parameters

| Parameter | Description |
| --- | --- |
| prefabRoot | The root GameObject of a Prefab asset. |
| scene | The scene to search for Prefab instances. The scene you specify must be valid and loaded. |

### Returns

**GameObject[]**
The root GameObjects for all instances of the Prefab asset with root `prefabRoot`.

### Description

Retrieves the root GameObjects for all instances of the Prefab asset with root `prefabRoot` found in all currently loaded scenes. If `prefabRoot` is not a valid Prefab asset root GameObject, an `ArgumentException` is thrown.

FindAllInstancesOfPrefab will not return nested Prefab instances.

```csharp
using UnityEditor;
using UnityEngine;
using UnityEngine.SceneManagement;
using NUnit.Framework;

public class Example : MonoBehaviour
{
    public GameObject prefabAssetRoot;
    private void Start()
    {
        var expectedInstance = (GameObject)PrefabUtility.InstantiatePrefab(prefabAssetRoot);
        var instances = PrefabUtility.FindAllInstancesOfPrefab(prefabAssetRoot);
        Assert.AreEqual(1, instances.Length);
        Assert.AreEqual(expectedInstance, instances[0]);
    }
}
```

---

### Description

Returns the root GameObjects for all instances of the Prefab asset with root `prefabRoot` found in `scene`. If `prefabRoot` is not a valid Prefab asset root GameObject, or `scene` is not valid and loaded, `ArgumentException` is thrown.

FindAllInstancesOfPrefab will not return nested Prefab instances.

```csharp
using UnityEditor;
using UnityEngine;
using UnityEngine.SceneManagement;
using NUnit.Framework;

public class Example : MonoBehaviour
{
    public GameObject prefabAssetRoot;
    private void Start()
    {
        var expectedInstance = (GameObject)PrefabUtility.InstantiatePrefab(prefabAssetRoot);
        var instances = PrefabUtility.FindAllInstancesOfPrefab(prefabAssetRoot, SceneManager.GetActiveScene());
        Assert.AreEqual(1, instances.Length);
        Assert.AreEqual(expectedInstance, instances[0]);
    }
}
```
