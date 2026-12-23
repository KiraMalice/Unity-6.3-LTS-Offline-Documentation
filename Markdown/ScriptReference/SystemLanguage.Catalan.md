---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemLanguage.Catalan.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemLanguage.Catalan.html"
source_sha256: b51213f4c258f445ca82b99cf984cb00973747ed471251756b638b51a87bf06e
---

# [SystemLanguage](SystemLanguage.md).Catalan

## Declaration

```csharp

```

### Description

Indicates that the operating system's language is Catalan.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        //This checks if your computer's operating system is in the Catalan language
        if (Application.systemLanguage == SystemLanguage.Catalan)
        {
            //Outputs into console that the system is Catalan
            Debug.Log("This system is in Catalan. ");
        }
    }
}
```
