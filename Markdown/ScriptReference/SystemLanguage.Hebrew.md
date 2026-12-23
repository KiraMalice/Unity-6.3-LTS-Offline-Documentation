---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemLanguage.Hebrew.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemLanguage.Hebrew.html"
source_sha256: 06e8948c8f5200232c4285439081b736105fa08fd1c8b3d7063aacf2ec8500f2
---

# [SystemLanguage](SystemLanguage.md).Hebrew

## Declaration

```csharp

```

### Description

Indicates that the operating system's language is Hebrew.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        //This checks if your computer's operating system is in the Hebrew language
        if (Application.systemLanguage == SystemLanguage.Hebrew)
        {
            //Outputs into console that the system is Hebrew
            Debug.Log("This system is in Hebrew. ");
        }
    }
}
```
