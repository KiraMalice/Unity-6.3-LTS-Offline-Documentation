---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Undo-undoRedoEvent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Undo-undoRedoEvent.html"
source_sha256: ca689388029fd83d195e48e832084c7852f981761b6659d5337bf151f59580a1
---

# [Undo](Undo.md).undoRedoEvent

## Declaration

```csharp
public static Undo.UndoRedoEventCallback undoRedoEvent;
```

### Description

Callback that is triggered after any undo or redo event.

```csharp
using UnityEditor;
using UnityEngine;

public class ExampleUndoRedoEventScript : MonoBehaviour
{
    void Start()
    {
        Undo.undoRedoEvent += OnUndoRedoEvent;
    }

    void OnDestroy()
    {
        Undo.undoRedoEvent -= OnUndoRedoEvent;
    }

    void OnUndoRedoEvent(in UndoRedoInfo info)
    {
        // code for the action to take on Undo or Redo event
    }
}
```
