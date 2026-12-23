---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Undo.RegisterChildrenOrderUndo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Undo.RegisterChildrenOrderUndo.html"
source_sha256: ab16b98a4a4b719361c5708ef22dc4a95c0e14788a89c8100cb801995994bafc
---

# [Undo](Undo.md).RegisterChildrenOrderUndo

## Declaration

```csharp
public static void RegisterChildrenOrderUndo(Object objectToUndo,
string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| objectToUndo | The object whose child order should be recorded on the undo stack. |
| name | The name of the undo operation. |

### Description

Stores a copy of the order of the object's children on the undo stack.

If the undo is performed, the order of the object's children will be restored to the recorded state.

```csharp
using UnityEngine;
using UnityEditor;

public class UndoExamples
{
    [MenuItem("Undo Examples/RegisterChildrenOrderUndo")]
    static void Example()
    {
        var parent = new GameObject("Parent");
        for (int childIndex = 0; childIndex < 5; childIndex += 1)
        {
            var child = new GameObject($"Child{childIndex}");
            child.transform.parent = parent.transform;
        }

        // Store the states of the parent object.
        Undo.RegisterChildrenOrderUndo(parent.transform, "Set as last sibling");
        parent.transform.GetChild(0).SetAsLastSibling();

        // If you choose "Edit->Undo Set as last sibling" from the main menu now, the order of the children will be restored.
    }
}
```
