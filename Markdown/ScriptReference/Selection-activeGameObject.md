---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Selection-activeGameObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Selection-activeGameObject.html"
source_sha256: a7ef864f9640f27051ac7c60ff79d30d7c2e8c886ef8fe763e680440231de34e
---

# [Selection](Selection.md).activeGameObject

## Declaration

```csharp
public static GameObject activeGameObject;
```

### Description

Returns the active game object. (The one shown in the inspector).

It will also return game objects that might be Prefabs or non-modifiable objects.

```csharp
using UnityEngine;
using UnityEditor;

class Example : EditorWindow
{
    // Rotates the selected Game Object +45 degrees if the user presses 'g'
    // or -45 degrees if the user presses 'Shift + g'
    // If no object is selected, the Menus are grayed out.

    [MenuItem("Example/Rotate Green +45 _g")]
    static void RotateGreenPlus45()
    {
        GameObject obj = Selection.activeGameObject;
        obj.transform.Rotate(Vector3.up * 45);
    }

    [MenuItem("Example/Rotate Green +45 _g", true)]
    static bool ValidatePlus45()
    {
        return Selection.activeGameObject != null;
    }

    [MenuItem("Example/Rotate green -45 #g")]
    static void RotateGreenMinus45()
    {
        GameObject obj = Selection.activeGameObject;
        obj.transform.Rotate(Vector3.down * 45);
    }

    [MenuItem("Example/Rotate green -45 #g", true)]
    static bool ValidateMinus45()
    {
        return Selection.activeGameObject != null;
    }
}
```
