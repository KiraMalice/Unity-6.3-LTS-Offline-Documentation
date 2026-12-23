---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemLanguage.Finnish.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemLanguage.Finnish.html"
source_sha256: 166c6bdb31dbd5684695091e724814fef6f1c43724f52ecae9c3c74bf3d67857
---

# [SystemLanguage](SystemLanguage.md).Finnish

## Declaration

```csharp

```

### Description

Indicates that the operating system's language is Finnish.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        //This checks if your computer's operating system is in the Finnish language
        if (Application.systemLanguage == SystemLanguage.Finnish)
        {
            //Outputs into console that the system is Finnish
            Debug.Log("This system is in Finnish. ");
        }
    }
}
```
