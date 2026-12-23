---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Application-isEditor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Application-isEditor.html"
source_sha256: 0daedc81b39d0f8e22e4872d865e0ac69c12240cbd2b78dcea287baae137c2fc
---

# [Application](Application.md).isEditor

## Declaration

```csharp
public static bool isEditor;
```

### Description

Whether the game is running inside the Unity Editor (Read Only).

Returns true if the game is being run from the Unity Editor; false if run from any deployment target.

```csharp
using UnityEngine;

class Example : MonoBehaviour
{
    void Start()
    {
        if (Application.isEditor)
        {
            print("We are running this from inside of the editor!");
        }
    }
}
```
