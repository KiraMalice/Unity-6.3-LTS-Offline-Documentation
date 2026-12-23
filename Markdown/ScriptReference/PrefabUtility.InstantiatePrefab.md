---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.InstantiatePrefab.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.InstantiatePrefab.html"
source_sha256: ceda0e71021d07944f3f4201d6f37a49a349bee8723c60a02e8e32053c62a96d
---

# [PrefabUtility](PrefabUtility.md).InstantiatePrefab

## Declaration

```csharp
public static Object InstantiatePrefab(Object assetComponentOrGameObject);
```

## Declaration

```csharp
public static Object InstantiatePrefab(Object assetComponentOrGameObject,
SceneManagement.Scene destinationScene);
```

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| assetComponentOrGameObject | Prefab Asset to instantiate. |
| destinationScene | Scene to instantiate the Prefab in. |

### Returns

**Object**
The GameObject at the root of the Prefab.

### Description

Instantiates the given Prefab in a given Scene.

This is similar to Instantiate but creates a Prefab connection to the Prefab.
If you do not specify a Scene handle, the Prefab is instantiated in the active Scene.  
  
**Note:** You should not instantiate Prefabs from the [OnValidate()](MonoBehaviour.OnValidate.md) or [Awake()](MonoBehaviour.Awake.md) method. This is because the order in which GameObjects become awake is not deterministic, and therefore can result in unexpected behaviour. If you try this, Unity will generate a warning reading "SendMessage cannot be called during Awake, CheckConsistency, or OnValidate".

```csharp
using UnityEngine;
using UnityEditor;

public class Example
{
    [MenuItem("Examples/Instantiate Selected")]
    static void InstantiatePrefab()
    {
        Selection.activeObject = PrefabUtility.InstantiatePrefab(Selection.activeObject as GameObject);
    }

    [MenuItem("Examples/Instantiate Selected", true)]
    static bool ValidateInstantiatePrefab()
    {
        GameObject go = Selection.activeObject as GameObject;
        if (go == null)
            return false;

        return PrefabUtility.IsPartOfPrefabAsset(go);
    }
}
```
