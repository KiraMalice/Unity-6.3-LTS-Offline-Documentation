---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Object.FindObjectsByType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Object.FindObjectsByType.html"
source_sha256: 3f3469e4b31feddfa8ff78d400ecabf288647ad894653b95c47eda59a1521ab3
---

# [Object](Object.md).FindObjectsByType

[Switch to Manual](../Manual/class-Object.md "Go to Object Component in the Manual")

## Declaration

```csharp
public static Object[] FindObjectsByType(Type type,
FindObjectsInactive findObjectsInactive,
FindObjectsSortMode sortMode);
```

## Declaration

```csharp
public static Object[] FindObjectsByType(Type type,
FindObjectsSortMode sortMode);
```

### Parameters

| Parameter | Description |
| --- | --- |
| type | The type of object to find. Must be a reference type derived from UnityEngine.Object. |
| findObjectsInactive | Whether to include components attached to inactive GameObjects. If you don't specify this parameter, this function doesn't include inactive objects in the results. |
| sortMode | Whether and how to sort the returned array. Not sorting saves time, which can be significant if the search returns many objects. |

### Returns

**Object[]**
An array of objects.

### Description

Retrieves a list of all loaded objects of Type `type` and sorts the results according to `sortMode`.

`FindObjectsByType` doesn't return assets (for example meshes, textures, or prefabs). It also doesn't return objects that have [HideFlags.DontSave](HideFlags.DontSave.md) set.Use [Resources.FindObjectsOfTypeAll](Resources.FindObjectsOfTypeAll.md) to avoid these limitations.  
  
You can't use `Object.FindObjectsByType` with interfaces directly. Instead, find all components of a base type and then filter the results by interface using LINQ's `OfType`.  
  
In the Editor, `FindObjectsByType` searches the Scene view by default. If you want to find an object in the Prefab stage, use the [StageUtility](SceneManagement.StageUtility.md) APIs.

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
            var foundCanvasObjects = FindObjectsByType<CanvasRenderer>(FindObjectsSortMode.None);
            var foundTextMeshObjects = FindObjectsByType(typeof(TextMesh), FindObjectsSortMode.None);
            Debug.Log(foundCanvasObjects + " : " + foundCanvasObjects.Length);
            Debug.Log(foundTextMeshObjects + " : " + foundTextMeshObjects.Length);
        }
    }
}
```

Additional resources: [Object.FindFirstObjectByType](Object.FindFirstObjectByType.md), [Object.FindAnyObjectByType](Object.FindAnyObjectByType.md).

---

## Declaration

```csharp
public static T[] FindObjectsByType(FindObjectsSortMode sortMode);
```

## Declaration

```csharp
public static T[] FindObjectsByType(FindObjectsInactive findObjectsInactive,
FindObjectsSortMode sortMode);
```

### Parameters

| Parameter | Description |
| --- | --- |
| findObjectsInactive | Whether to include components attached to inactive GameObjects. If you don't specify this parameter, this function doesn't include inactive objects in the results. |
| sortMode | Whether and how to sort the returned array. Not sorting saves time, which can be significant if the search returns many objects. |

### Returns

**T[]**
The array of objects found matching the type specified.

### Description

Retrieves a list of all loaded objects of Type T.
