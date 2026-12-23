---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Object.FindObjectOfType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Object.FindObjectOfType.html"
source_sha256: 34ed9e31952023a017fbc832ec14c1651e3f19008490b08c1e8d7c5c8fce14b7
---

**Method group is Obsolete**

# [Object](Object.md).FindObjectOfType

[Switch to Manual](../Manual/class-Object.md "Go to Object Component in the Manual")

## Declaration

```csharp
Obsolete 


public static T FindObjectOfType();
```

## Declaration

```csharp
Obsolete 


public static T FindObjectOfType(bool includeInactive);
```

## Declaration

```csharp
Obsolete 


public static Object FindObjectOfType(Type type);
```

## Declaration

```csharp
Obsolete 


public static Object FindObjectOfType(Type type,
bool includeInactive);
```

### Parameters

| Parameter | Description |
| --- | --- |
| type | The type of object to find. |
| includeInactive | Whether to include components attached to inactive GameObjects. If you don't specify this parameter, this function doesn't include inactive objects in the results. |

### Returns

**T**
**Object** The first active loaded object that matches the specified type. It returns null if no Object matches the type.

### Description

Returns the first active loaded object of Type `type`.

Object.FindObjectOfType will not return Assets (meshes, textures, prefabs, ...) or inactive objects. It will not return an object that has [HideFlags.DontSave](HideFlags.DontSave.md) set.  
  
Please note that this function is very slow. It is not recommended to use this function every frame. In most cases you can use the singleton pattern instead.  
  
**Obsolete**: This function is obsolete, use [Object.FindFirstObjectByType](Object.FindFirstObjectByType.md) as a direct replacement or the faster [Object.FindAnyObjectByType](Object.FindAnyObjectByType.md) if any object of the specified type is acceptable.  
  
See Also: [Object.FindFirstObjectByType](Object.FindFirstObjectByType.md), [Object.FindAnyObjectByType](Object.FindAnyObjectByType.md), Object.FindObjectsOfType.

```csharp
using UnityEngine;
using System.Collections;

// Search for any object of Types TextMesh and CanvasRenderer,
// if found print the names, else print a message
// that says that it was not found.
public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        TextMesh texture = (TextMesh)FindObjectOfType(typeof(TextMesh));
        if (texture)
            Debug.Log("TextMesh object found: " + texture.name);
        else
            Debug.Log("No TextMesh object could be found");

        CanvasRenderer canvas = FindObjectOfType<CanvasRenderer>();
        if (canvas)
            Debug.Log("CanvasRenderer object found: " + canvas.name);
        else
            Debug.Log("No CanvasRenderer object could be found");
    }
}
```
