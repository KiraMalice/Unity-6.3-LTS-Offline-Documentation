---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Object.FindFirstObjectByType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Object.FindFirstObjectByType.html"
source_sha256: acdf1e4c62a88e8c6a709888729519a2cf11d6090a69c9ab4a7ee3f7c89d3e2d
---

# [Object](Object.md).FindFirstObjectByType

[Switch to Manual](../Manual/class-Object.md "Go to Object Component in the Manual")

## Declaration

```csharp
public static T FindFirstObjectByType();
```

## Declaration

```csharp
public static T FindFirstObjectByType(FindObjectsInactive findObjectsInactive);
```

## Declaration

```csharp
public static Object FindFirstObjectByType(Type type);
```

## Declaration

```csharp
public static Object FindFirstObjectByType(Type type,
FindObjectsInactive findObjectsInactive);
```

### Parameters

| Parameter | Description |
| --- | --- |
| type | The type of object to find. |
| findObjectsInactive | Whether to include components attached to inactive GameObjects. If you don't specify this parameter, this function doesn't include inactive objects in the results. |

### Returns

**T**
Returns the first active loaded object that matches the specified type. If no object matches the specified type, returns null.

### Description

Retrieves the first active loaded object of Type `type`.

Object.FindFirstObjectByType doesn't return Assets (for example meshes, textures, or prefabs), or inactive objects. It also doesn't return objects that have [HideFlags.DontSave](HideFlags.DontSave.md) set.  
  
**Note**: This function is very resource intensive. It's best practice to not use this function every frame and instead, in most cases, use the singleton pattern.
Alternatively if you only need any instance of a matching object rather than the first one you can use the faster [Object.FindAnyObjectByType](Object.FindAnyObjectByType.md)  
  
See Also: [Object.FindAnyObjectByType](Object.FindAnyObjectByType.md), [Object.FindObjectsByType](Object.FindObjectsByType.md).

```csharp
using UnityEngine;
using System.Collections;

// Search for the first active TextMesh and first active or inactive CanvasRenderer.
// If found print the names, else print a message saying none were found.
public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        TextMesh texture = (TextMesh)FindFirstObjectByType(typeof(TextMesh));
        if (texture)
            Debug.Log("TextMesh object found: " + texture.name);
        else
            Debug.Log("No TextMesh object could be found");
// Include inactive objects in search for CanvasRenderer
        CanvasRenderer canvas = FindFirstObjectByType<CanvasRenderer>(FindObjectsInactive.Include);
        if (canvas)
            Debug.Log("CanvasRenderer object found: " + canvas.name);
        else
            Debug.Log("No CanvasRenderer object could be found");
    }
}
```
