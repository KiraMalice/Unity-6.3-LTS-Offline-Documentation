---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorWindow.OnProjectChange.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorWindow.OnProjectChange.html"
source_sha256: d5c5d1c7c466195693a64723541ebb72db2c5b29b153326f21215493f1a93be7
---

# [EditorWindow](EditorWindow.md).OnProjectChange()

## Declaration

```csharp

```

### Description

Handler for message that is sent whenever the state of the project changes.

Actions that trigger this message include creating, renaming, or reparenting assets,
as well as moving or renaming folders in the project. Note that the message is not sent
immediately in response to these actions, but rather during the next update of the editor application.  
  
Actions taken with assets that have [HideFlags.HideInHierarchy](HideFlags.HideInHierarchy.md) set will not cause this message to be sent.  
  
The [OnProjectChange](EditorWindow.OnProjectChange.md) message is used to report when the items in the Project
window change. Changes can include examples such as new GameObjects or Materials
being added to the project. Additionally, adding folders with no contents will
work as expected. As a final example [OnProjectChange](EditorWindow.OnProjectChange.md) will be used to
see any changes in the Project window.
  
Additional resources: [EditorApplication.projectChanged](EditorApplication-projectChanged.md).
.

```csharp
using UnityEditor;

class MyEditor : EditorWindow
{
    void OnProjectChange()
    {
         // Update editor according to changes in the Project
    }
}
```
