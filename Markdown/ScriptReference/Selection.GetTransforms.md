---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Selection.GetTransforms.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Selection.GetTransforms.html"
source_sha256: 34a2808dfab3c15fc27aebfb416f98a1045a95b8e5a0de904f6b18ab01057ab8
---

# [Selection](Selection.md).GetTransforms

## Declaration

```csharp
public static Transform[] GetTransforms(SelectionMode mode);
```

### Parameters

| Parameter | Description |
| --- | --- |
| mode | Options for refining the selection. Refer to [SelectionMode](SelectionMode.md) for the available modes. |

### Returns

**Transform[]**
The transforms of the selected objects determined by the `mode`.

### Description

Retrieves the transforms of selected objects.

Retrieves the transform of the current Editor selection after applying the provided [SelectionMode](SelectionMode.md) flags. You can use this to iterate through relevant scene objects (such as editable transforms) and perform batch operations on them.

```csharp
using UnityEngine;
using UnityEditor;


class CreateParentForTransforms : ScriptableObject
{
    [MenuItem("Example/Create Parent For Selection _p")]
    static void MenuInsertParent()
    {
        Transform[] selection = Selection.GetTransforms(
            SelectionMode.TopLevel | SelectionMode.Editable);
        GameObject newParent = new GameObject("Parent");

        foreach (Transform t in selection)
        {
            t.parent = newParent.transform;
        }
    }

    // Disable the menu if there is nothing selected
    [MenuItem("Example/Create Parent For Selection _p", true)]
    static bool ValidateSelection()
    {
        return Selection.activeGameObject != null;
    }
}
```
