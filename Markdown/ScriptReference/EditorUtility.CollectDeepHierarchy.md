---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUtility.CollectDeepHierarchy.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUtility.CollectDeepHierarchy.html"
source_sha256: 2a2438847ee5ce716f2a59061cb85fc9aae17eb758aac603a47ecc2c6ce1bc67
---

# [EditorUtility](EditorUtility.md).CollectDeepHierarchy

## Declaration

```csharp
public static Object[] CollectDeepHierarchy(Object[] roots);
```

### Parameters

| Parameter | Description |
| --- | --- |
| roots | Array of objects where the search will start. |

### Returns

**Object[]**
Array of objects heirarchically attached to the search array.

### Description

Collect all objects in the hierarchy rooted at each of the given objects.

This is most useful for linearizing entire GameObject hierarchies including all their components.  
Note that the traversal will not include assets referenced from within the hierarchy. For example, having a MeshFilter component in the hierarchy will not cause the referenced Mesh to be included in the resulting list.

```csharp
using UnityEngine;
using UnityEditor;

public class CollectHierarchyExample : MonoBehaviour
{
    void Start()
    {
        // Create two GameObjects
        GameObject  parent = new GameObject();
        GameObject  child = new GameObject();
        Object[]    roots = new Object[] { parent };

        // Name them
        parent.name = "Parent";
        child.name = "Child";

        // Make one a child of the other.
        child.transform.parent = parent.transform;

        // Collect entire hierarchy
        Object[] result = EditorUtility.CollectDeepHierarchy(roots);

        // Dump results.  Will log four objects to the console;
        // two GameObjects ("Parent" and "Child") and two Transform
        // components (one belonging to "Parent" and one belonging to
        // "Child")
        foreach (Object obj in result)
            Debug.Log(obj);
    }
}
```
