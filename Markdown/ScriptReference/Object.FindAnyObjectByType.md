---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Object.FindAnyObjectByType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Object.FindAnyObjectByType.html"
source_sha256: 581e8c2568d7e07064a2aa390f3664e13ac227484b5969110996c11f6bb59a8e
---

# [Object](Object.md).FindAnyObjectByType

[Switch to Manual](../Manual/class-Object.md "Go to Object Component in the Manual")

## Declaration

```csharp
public static T FindAnyObjectByType();
```

### Returns

**T**
Returns an arbitrary active loaded object that matches the specified type. If no object matches the specified type, returns null.

### Description

Retrieves any active loaded object of Type T.

`Object.FindAnyObjectByType` doesn't return assets (for example meshes, textures, or prefabs), or inactive objects. It also doesn't return objects that have [HideFlags.DontSave](HideFlags.DontSave.md) set.  
  
The object that this method returns isn't guaranteed to be the same between calls, but it is always of the specified type. This method is faster than [Object.FindFirstObjectByType](Object.FindFirstObjectByType.md) if you don't need a specific object instance.  
  
See Also: [Object.FindFirstObjectByType](Object.FindFirstObjectByType.md), [Object.FindObjectsByType](Object.FindObjectsByType.md).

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
        TextMesh texture = (TextMesh)FindAnyObjectByType(typeof(TextMesh));
        if (texture)
            Debug.Log("TextMesh object found: " + texture.name);
        else
            Debug.Log("No TextMesh object could be found");

        CanvasRenderer canvas = FindAnyObjectByType<CanvasRenderer>();
        if (canvas)
            Debug.Log("CanvasRenderer object found: " + canvas.name);
        else
            Debug.Log("No CanvasRenderer object could be found");
    }
}
```

---

## Declaration

```csharp
public static T FindAnyObjectByType(FindObjectsInactive findObjectsInactive);
```

### Parameters

| Parameter | Description |
| --- | --- |
| findObjectsInactive | Whether to include components attached to inactive GameObjects. |

### Returns

**T**
An arbitrary loaded object that matches the specified type. If no object matches the specified type, returns null.

### Description

Retrieves any loaded object of type T, with the option to include inactive objects.

---

## Declaration

```csharp
public static Object FindAnyObjectByType(Type type);
```

### Parameters

| Parameter | Description |
| --- | --- |
| type | The type of object to find. |

### Returns

**Object**
An arbitrary active loaded object that matches the specified type. If no object matches the specified type, returns null.

### Description

Retrieves any active loaded object of the specified type.

---

## Declaration

```csharp
public static Object FindAnyObjectByType(Type type,
FindObjectsInactive findObjectsInactive);
```

### Parameters

| Parameter | Description |
| --- | --- |
| type | The type of object to find. |
| findObjectsInactive | Whether to include components attached to inactive GameObjects. |

### Returns

**Object**
An arbitrary loaded object that matches the specified type. If no object matches the specified type, returns null.

### Description

Retrieves any loaded object of the specified type, with the option to include inactive objects.
