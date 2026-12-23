---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemLanguage.Faroese.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemLanguage.Faroese.html"
source_sha256: 33e7b504ec041155c300eefe657e59c9bdecd0068882a30d3bf7939c7c5b25f8
---

# [SystemLanguage](SystemLanguage.md).Faroese

## Declaration

```csharp

```

### Description

Indicates that the operating system's language is Faroese.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        //This checks if your computer's operating system is in the Faroese language
        if (Application.systemLanguage == SystemLanguage.Faroese)
        {
            //Outputs into console that the system is Faroese
            Debug.Log("This system is in Faroese.");
        }
    }
}
```
