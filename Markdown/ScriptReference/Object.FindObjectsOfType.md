---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Object.FindObjectsOfType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Object.FindObjectsOfType.html"
source_sha256: 41383a67a8593ae53dc6578078edab9a3a797e449dcc00bdd961508323b43df3
---

**Method group is Obsolete**

# [Object](Object.md).FindObjectsOfType

[Switch to Manual](../Manual/class-Object.md "Go to Object Component in the Manual")

## Declaration

```csharp
Obsolete 


public static Object[] FindObjectsOfType(Type type);
```

## Declaration

```csharp
Obsolete 


public static Object[] FindObjectsOfType(Type type,
bool includeInactive);
```

## Declaration

```csharp
Obsolete 


public static T[] FindObjectsOfType(bool includeInactive);
```

## Declaration

```csharp
Obsolete 


public static T[] FindObjectsOfType();
```

### Parameters

| Parameter | Description |
| --- | --- |
| type | The type of object to find. |
| includeInactive | If true, components attached to inactive GameObjects are also included. |

### Returns

**Object[]**
The array of objects found matching the type specified.

### Description

Gets a list of all loaded objects of Type `type`.

This does not return assets (such as meshes, textures or prefabs), or objects with [HideFlags.DontSave](HideFlags.DontSave.md) set.
Objects attached to inactive GameObjects are only included if `includeInactive` is set to true.
Use [Resources.FindObjectsOfTypeAll](Resources.FindObjectsOfTypeAll.md) to avoid these limitations.  
  
In Editor, this searches the Scene view by default. If you want to find an object in the Prefab stage, see the [StageUtility](SceneManagement.StageUtility.md) APIs.  
  
**Note**: This function is very slow. It is not recommended to use this function every frame.
In most cases you can use the singleton pattern instead.  
  
**Obsolete**: This function is obsolete, use [Object.FindObjectsByType](Object.FindObjectsByType.md) instead. This replacement allows you to specify whether to sort the resulting array. FindObjectsOfType() always sorts by InstanceID, so calling FindObjectsByType(FindObjectsSortMode.InstanceID) produces identical results. If you specify not to sort the array, the function runs significantly faster, however, the order of the results can change between calls.

```csharp
using UnityEngine;

// Ten GameObjects are created and have TextMesh and
// CanvasRenderer components added.
// When the game runs press the Space key to display the
// number of TextMesh and CanvasRenderer components.

public class ScriptExample : MonoBehaviour
{
    private const int count = 10;

    void Start()
    {
        var gameObjects = new GameObject[count];
        var expectedTextMeshObjects = new TextMesh[count];
        var expectedCanvasObjects = new CanvasRenderer[count];

        for (var i = 0; i < count; ++i)
        {
            gameObjects[i] = new GameObject();
            expectedTextMeshObjects[i] = gameObjects[i].AddComponent<TextMesh>();
            expectedCanvasObjects[i] = gameObjects[i].AddComponent<CanvasRenderer>();
        }
    }

    void Update()
    {
        if (Input.GetKeyDown(KeyCode.Space))
        {
            var foundCanvasObjects = FindObjectsOfType<CanvasRenderer>();
            var foundTextMeshObjects = FindObjectsOfType(typeof(TextMesh));
            Debug.Log(foundCanvasObjects + " : " + foundCanvasObjects.Length);
            Debug.Log(foundTextMeshObjects + " : " + foundTextMeshObjects.Length);
        }
    }
}
```

Additional resources: [Object.FindObjectsByType](Object.FindObjectsByType.md).
