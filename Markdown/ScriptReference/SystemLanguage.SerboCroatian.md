---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemLanguage.SerboCroatian.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemLanguage.SerboCroatian.html"
source_sha256: e3685e93ef2b3256cc53b4a5303c0a4faf24f03be6197f4009d2cc43daf7eeaa
---

# [SystemLanguage](SystemLanguage.md).SerboCroatian

## Declaration

```csharp

```

### Description

Indicates that the operating system's language is Serbo-Croatian.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        //This checks if your computer's operating system is in the Serbo-Croatian language
        if (Application.systemLanguage == SystemLanguage.SerboCroatian)
        {
            //Outputs into console that the system is Serbo-Croatian
            Debug.Log("This system is in Serbo-Croatian. ");
        }
    }
}
```
