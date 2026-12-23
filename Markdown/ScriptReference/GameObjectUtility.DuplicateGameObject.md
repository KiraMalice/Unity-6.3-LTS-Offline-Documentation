---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GameObjectUtility.DuplicateGameObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GameObjectUtility.DuplicateGameObject.html"
source_sha256: 5ba128edfb954961fba05edd698b997bfec736009ca91b8d16ef46843e50978b
---

# [GameObjectUtility](GameObjectUtility.md).DuplicateGameObject

## Declaration

```csharp
public static GameObject DuplicateGameObject(GameObject gameObject);
```

### Parameters

| Parameter | Description |
| --- | --- |
| gameObject | The GameObject to be duplicated. |

### Returns

**GameObject**
The duplicated GameObject.

### Description

Duplicates a single GameObject and returns the new GameObject.

Duplicates a GameObject within a Scene. The duplicated GameObject will be on the same level in the hierarchy as the original GameObject, and they will share the same parent. If there are any children or components that belong to the original GameObject, the duplicate will have them as well.  
  
For duplicating more than one GameObject use [DuplicateGameObjects](GameObjectUtility.DuplicateGameObjects.md). For duplicating Assets use [CopyAsset](GameObjectUtility.CopyAsset.md).

```csharp
using UnityEngine;
using UnityEditor;

public static class DuplicateGameObjectExample
{
    // Create context menu
    [MenuItem("Example/DuplicateGameObject")]
    public static void DuplicateTest()
    {
        // The original GameObject
        GameObject gameObject = new GameObject();

        // The duplicated GameObject
        GameObject duplicatedGameObject = GameObjectUtility.DuplicateGameObject(gameObject);

        // Display the names of the original and duplicated GameObjects in the console
        Debug.Log("The original GameObject: " + gameObject.name);
        Debug.Log("The duplicated GameObject: " + duplicatedGameObject.name);
    }
}
```

Any errors and warnings from the duplication operation are reported in the log and the console.
