---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemLanguage.German.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemLanguage.German.html"
source_sha256: afe2f5a4e1a75d10b33b099472f9d73a1d4cb6c0e54fc148e0fd9b45db645a63
---

# [SystemLanguage](SystemLanguage.md).German

## Declaration

```csharp

```

### Description

Indicates that the operating system's language is German.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        //This checks if your computer's operating system is in the German language
        if (Application.systemLanguage == SystemLanguage.German)
        {
            //Outputs into console that the system is German
            Debug.Log("This system is in German. ");
        }
    }
}
```
