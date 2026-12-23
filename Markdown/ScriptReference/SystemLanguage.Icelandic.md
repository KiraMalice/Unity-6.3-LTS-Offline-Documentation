---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemLanguage.Icelandic.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemLanguage.Icelandic.html"
source_sha256: b51d0f6843ff58a015a2c9be8709b05ea57519cbe6a179dda791048df041d445
---

# [SystemLanguage](SystemLanguage.md).Icelandic

## Declaration

```csharp

```

### Description

Indicates that the operating system's language is Icelandic.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        //This checks if your computer's operating system is in the Icelandic language
        if (Application.systemLanguage == SystemLanguage.Icelandic)
        {
            //Outputs into console that the system is Icelandic
            Debug.Log("This system is in Icelandic. ");
        }
    }
}
```
