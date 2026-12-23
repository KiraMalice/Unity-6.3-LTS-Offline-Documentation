---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorApplication-wantsToQuit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorApplication-wantsToQuit.html"
source_sha256: 2727e58ace4f8d0b373473b90f35ed8fbd6d051b3bbc2f77450377cdf4d82a38
---

# [EditorApplication](EditorApplication.md).wantsToQuit

## Declaration

```csharp

```

### Description

Unity raises this event when the editor application wants to quit.

Add an event handler to this event to receive a notification that the application is attempting to quit.  
  
When this event is raised the quit process has started but can be cancelled. This means the editor is not guaranteed to quit. For a guaranteed quit event take a look at [EditorApplication.quitting](EditorApplication-quitting.md)  
  
Return true and the quit process will continue.
Return false and quit process will cancel.

```csharp
using UnityEngine;
using UnityEditor;

// Ensure class initializer is called whenever scripts recompile
[InitializeOnLoad]
public class EditorWantsToQuitExample
{
    static bool WantsToQuit()
    {
        Debug.Log("Editor prevented from quitting.");
        return false;
    }

    static EditorWantsToQuitExample()
    {
        EditorApplication.wantsToQuit += WantsToQuit;
    }
}
```

Additional resources: [EditorApplication.quitting](EditorApplication-quitting.md).
