---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ContextMenu.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ContextMenu.html"
source_sha256: 8d2b44b3bda61f30434163b09d33d81de0cfaf9523b7ff4379f2453a2d35b68c
---

# ContextMenu

class in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Use the ContextMenu attribute to add commands to the context menu of the Inspector window.

In the Inspector window of the attached script, when the user selects the context menu,
the function executes.  
  
This is most useful for automatically setting up Scene data from the script.
The function has to be non-static.  
  
If you want to create a context menu when you right-click a property in the Inspector, use [EditorApplication.contextualPropertyMenu](EditorApplication-contextualPropertyMenu.md).   
  
If you want to create a menu item that invokes a static function when it is selected, refer to [MenuItem](MenuItem.md).

```csharp
using UnityEngine;

public class ContextTesting : MonoBehaviour
{
    /// Add a context menu named "Do Something" in the inspector
    /// of the attached script.
    [ContextMenu("Do Something")]
    void DoSomething()
    {
        Debug.Log("Perform operation");
    }
}
```

### Constructors

| Constructor | Description |
| --- | --- |
| [ContextMenu](ContextMenu-ctor.md) | Adds the function to the context menu of the component. |
