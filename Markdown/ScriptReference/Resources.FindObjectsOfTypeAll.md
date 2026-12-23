---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Resources.FindObjectsOfTypeAll.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Resources.FindObjectsOfTypeAll.html"
source_sha256: aea6be3092e8fea3199618f3944a31fe39b0b00cf073dc9725603c9d56778693
---

# [Resources](Resources.md).FindObjectsOfTypeAll

## Declaration

```csharp
public static T[] FindObjectsOfTypeAll();
```

### Returns

**T[]**
A list of all objects of the given type.

### Description

Obtains a list of all objects of type `T`.

This method can return any type of Unity object that is loaded, such as GameObjects, prefabs, materials, meshes, and textures. It also lists internal objects, therefore be careful with the way you handle the returned objects.  
  
Unlike `Object.FindObjectsOfType`, this method also lists disabled objects.   
  
The following example returns all GameObjects in the scene, in List<GameObject> format.

```csharp
using System.Collections.Generic;
using UnityEngine;
using UnityEditor;

public class ExampleScript : MonoBehaviour
{
    List<GameObject> GetAllObjectsOnlyInScene()
    {
        List<GameObject> objectsInScene = new List<GameObject>();

        foreach (GameObject go in Resources.FindObjectsOfTypeAll(typeof(GameObject)) as GameObject[])
        {
            // EditorUtility.IsPersistent is true for objects saved to disk as assets (such as prefabs).
            // The leading ! keeps only in-scene objects and excludes those assets.
            if (!EditorUtility.IsPersistent(go.transform.root.gameObject) && !(go.hideFlags == HideFlags.NotEditable || go.hideFlags == HideFlags.HideAndDontSave))
                objectsInScene.Add(go);
        }

        return objectsInScene;
    }
}
```

The following example returns all persistent GameObjects in a scene.

```csharp
using System.Collections.Generic;
using UnityEngine;
using UnityEditor;

public class ExampleScript : MonoBehaviour
{
    List<GameObject> GetNonSceneObjects()
    {
        List<GameObject> objectsInScene = new List<GameObject>();

        foreach (GameObject go in Resources.FindObjectsOfTypeAll(typeof(GameObject)) as GameObject[])
        {
            // This is the same query as the previous example, but without the leading ! on IsPersistent.
            // It keeps only persistent GameObjects (assets such as prefabs) and excludes in-scene objects.
            if (EditorUtility.IsPersistent(go.transform.root.gameObject) && !(go.hideFlags == HideFlags.NotEditable || go.hideFlags == HideFlags.HideAndDontSave))
                objectsInScene.Add(go);
        }

        return objectsInScene;
    }
}
```

---

## Declaration

```csharp
public static Object[] FindObjectsOfTypeAll(Type type);
```

### Parameters

| Parameter | Description |
| --- | --- |
| type | The type of object. |

### Returns

**Object[]**
Returns any array of loaded objects of type `type`.

### Description

Obtains all objects of type `type`.

This method uses non-generic types and can return any type of Unity object that is loaded, such as GameObjects, prefabs, materials, meshes, and textures. It also lists internal objects, so be careful how you handle the returned objects.  
  
Unlike Object.FindObjectsOfType this method also lists disabled objects.  
  
Note: This method is very slow. Avoid using it every frame.  
  
The following code example finds all GameObjects in the scene using non-generic methods:

```csharp
using UnityEngine;
using UnityEditor;
using System.Collections.Generic;

public class ExampleScript : MonoBehaviour
{
    List<UnityEngine.Object> GetSceneObjectsNonGeneric()
    {
        List<UnityEngine.Object> objectsInScene = new List<UnityEngine.Object>();

        foreach (UnityEngine.Object go in Resources.FindObjectsOfTypeAll(typeof(UnityEngine.Object)) as UnityEngine.Object[])
        {
            GameObject cGO = go as GameObject;
            if (cGO != null && !EditorUtility.IsPersistent(cGO.transform.root.gameObject) && !(go.hideFlags == HideFlags.NotEditable || go.hideFlags == HideFlags.HideAndDontSave))
                objectsInScene.Add(go);
        }

        return objectsInScene;
    }
}
```
