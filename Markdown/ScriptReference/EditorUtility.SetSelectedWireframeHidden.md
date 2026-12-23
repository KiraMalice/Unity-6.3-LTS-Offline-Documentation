---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUtility.SetSelectedWireframeHidden.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUtility.SetSelectedWireframeHidden.html"
source_sha256: 6f3b0dfcec1a5362c9ba55a3908e9feaff2e6024efd6478853a0a38be5ce6958
---

**Method group is Obsolete**

# [EditorUtility](EditorUtility.md).SetSelectedWireframeHidden

## Declaration

```csharp
Obsolete 


public static void SetSelectedWireframeHidden(Renderer renderer,
bool enabled);
```

### Description

Sets whether the selected Renderer's wireframe will be hidden when the GameObject it is attached to is selected.

![](../../StaticFiles/ScriptRefImages/EditorUtilitySetSelectedWireframeHidden.png)
  
*Cube with the wireframe hidden/shown.*

```csharp
using UnityEngine;
using UnityEditor;


// Shows / hides the wireframe of the objects in the Scene.

class ShowHideWireFrame : Editor
{
    [MenuItem("Examples/Show WireFrame %s")]
    static void Show()
    {
        foreach (GameObject obj in Selection.gameObjects)
        {
            Renderer rend = obj.GetComponent<Renderer>();

            if (rend)
            {
                EditorUtility.SetSelectedWireframeHidden(rend, false);
            }
        }
    }

    [MenuItem("Examples/Show WireFrame %s", true)]
    static bool CheckShow()
    {
        return Selection.activeGameObject != null;
    }

    [MenuItem("Examples/Hide WireFrame %h")]
    static void Hide()
    {
        foreach (GameObject obj in Selection.gameObjects)
        {
            var rend = obj.GetComponent<Renderer>();

            if (rend)
            {
                EditorUtility.SetSelectedWireframeHidden(rend, true);
            }
        }
    }

    [MenuItem("Examples/Hide WireFrame %h", true)]
    static bool CheckHide()
    {
        return Selection.activeGameObject != null;
    }
}
```
