---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorApplication-quitting.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorApplication-quitting.html"
source_sha256: b467f0e385fe842109372f6b3f8410ab5809ce5a2a3d6626c69f5b83f376a1cb
---

# [EditorApplication](EditorApplication.md).quitting

## Declaration

```csharp

```

### Description

Unity raises this event when the editor application is quitting.

Add an event handler to this event to receive a notification that the application is quitting.  
  
Note that this will not fire if the Editor is forced to quit or if there is a crash. This event is raised when the quitting process cannot be cancelled.  
  
To prevent the EditorApplication from quitting look at the [EditorApplication.wantsToQuit](EditorApplication-wantsToQuit.md) event.

```csharp
using UnityEngine;
using UnityEditor;

// Ensure class initializer is called whenever scripts recompile
[InitializeOnLoad]
public class EditorQuitExample
{
    static void Quit()
    {
        Debug.Log("Quitting the Editor");
    }

    static EditorQuitExample()
    {
        EditorApplication.quitting += Quit;
    }
}
```

Additional resources: [EditorApplication.wantsToQuit](EditorApplication-wantsToQuit.md).
