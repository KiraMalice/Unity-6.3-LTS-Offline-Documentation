---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Undo-postprocessModifications.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Undo-postprocessModifications.html"
source_sha256: c7ca4ffdc17781aa0066b21926c65ea007ec1cdd94b8c185a37471e268e6738e
---

# [Undo](Undo.md).postprocessModifications

## Declaration

```csharp
public static Undo.PostprocessModifications postprocessModifications;
```

### Description

Callback that is triggered whenever a new set of property modifications is created.

Additional resources: [PostprocessModifications](Undo.PostprocessModifications.md).

```csharp
using UnityEditor;
using UnityEngine;

public class ExamplePostprocessModificationScript : MonoBehaviour
{
    void Start()
    {
        Undo.postprocessModifications += MyPostprocessModificationsCallback;
    }

    void OnDestroy()
    {
        Undo.postprocessModifications -= MyPostprocessModificationsCallback;
    }

    UndoPropertyModification[] MyPostprocessModificationsCallback(UndoPropertyModification[] modifications)
    {
        // here, you can perform processing of the recorded modifications before returning them
        return modifications;
    }
}
```
