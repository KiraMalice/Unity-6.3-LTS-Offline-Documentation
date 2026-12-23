---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorApplication-hierarchyWindowChanged.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorApplication-hierarchyWindowChanged.html"
source_sha256: 8bcae77a221c426230b555a2a9254f9cc9676150a2992dee97cb107903c3562e
---

**Method group is Obsolete**

# [EditorApplication](EditorApplication.md).hierarchyWindowChanged

## Declaration

```csharp
Obsolete 

public static EditorApplication.CallbackFunction hierarchyWindowChanged;
```

### Description

A callback to be raised when an object in the hierarchy changes.  
  
Each time an object is (or a group of objects are) created, renamed, parented, unparented or destroyed this callback is raised.

Additional resources: [EditorWindow.OnHierarchyChange](EditorWindow.OnHierarchyChange.md).

```csharp
using UnityEditor;
using UnityEngine;

public class ExampleCode
{
    [MenuItem("Example/Hierarchy Window Changed")]
    static void Example()
    {
        EditorApplication.hierarchyWindowChanged += ExampleCallback;
    }

    static void ExampleCallback()
    {
        Object[] all = Resources.FindObjectsOfTypeAll(typeof(Object));
        Debug.Log("There are " + all.Length + " objects at the moment.");
    }
}
```

**Note:** Changing the HideFlags on an object will also cause this callback to be called.
