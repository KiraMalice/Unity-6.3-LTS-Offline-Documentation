---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Undo-undoRedoPerformed.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Undo-undoRedoPerformed.html"
source_sha256: 0decfcaee8c47e943885da13b8a2adbb49d6ddd4709fe651eff3d59951c7d4f8
---

# [Undo](Undo.md).undoRedoPerformed

## Declaration

```csharp
public static Undo.UndoRedoCallback undoRedoPerformed;
```

### Description

Callback that is triggered after an undo or a redo was executed.

For more information on whether the callback was called from an undo or a redo, use [undoRedoEvent](Undo-undoRedoEvent.md) instead.

```csharp
using UnityEditor;
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    void Start()
    {
        Undo.undoRedoPerformed += MyUndoRedoCallback;
    }

    void MyUndoRedoCallback()
    {
        // code for the action to take on Undo/Redo
    }
}
```
