---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.Provider.GetActivePlugin.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.Provider.GetActivePlugin.html"
source_sha256: 88a0ea299cff590a49c2dad499df0b92b7f61f4e50f200850d9e99b6626adf00
---

# [Provider](VersionControl.Provider.md).GetActivePlugin

## Declaration

```csharp
public static VersionControl.Plugin GetActivePlugin();
```

### Description

Gets the current, user selected verson control [Plugin](VersionControl.Plugin.md).

```csharp
using System.Collections.Generic;
using UnityEditor;
using UnityEditor.VersionControl;
using UnityEngine;

public class EditorScript : MonoBehaviour
{
    [MenuItem("Version Control/GetActivePlugin")]
    public static void ExampleGetActivePlugin()
    {
        Plugin plugin;
        plugin = Provider.GetActivePlugin();
        Debug.Log(plugin.name);
    }
}
```

The code above fetches the name of the currently used version control system.
