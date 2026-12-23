---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemLanguage.Latvian.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemLanguage.Latvian.html"
source_sha256: 78d84c915123e8536bb98d758a34fedb01e9147c699722386af5945161453b7b
---

# [SystemLanguage](SystemLanguage.md).Latvian

## Declaration

```csharp

```

### Description

Indicates that the operating system's language is Latvian.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        //This checks if your computer's operating system is in the Latvian language
        if (Application.systemLanguage == SystemLanguage.Latvian)
        {
            //Outputs into console that the system is Latvian
            Debug.Log("This system is in Latvian. ");
        }
    }
}
```
