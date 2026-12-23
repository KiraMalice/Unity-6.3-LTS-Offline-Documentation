---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Selection-activeTransform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Selection-activeTransform.html"
source_sha256: 4d48a1980a733c031b9fa872e996e55c9bbfea162f11bc5e7b76fe9743e4f2c2
---

# [Selection](Selection.md).activeTransform

## Declaration

```csharp
public static Transform activeTransform;
```

### Description

Returns the active transform. (The one shown in the inspector).

This never returns Prefabs or non-modifiable objects.

```csharp
using UnityEngine;
using UnityEditor;

class Example : EditorWindow
{
    class SelectionActiveTransform : ScriptableObject
    {
        [MenuItem("Example/Duplicate at Origin _d")]
        static void DuplicateSelected()
        {
            Instantiate(Selection.activeTransform, Vector3.zero, Quaternion.identity);
        }
    }

    //The menu item will be disabled if nothing is selected.
    [MenuItem("Example/Duplicate at Origin _d", true)]
    static bool ValidateSelection()
    {
        return Selection.activeTransform != null;
    }
}
```
