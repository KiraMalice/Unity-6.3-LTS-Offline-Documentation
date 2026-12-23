---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemLanguage.Unknown.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemLanguage.Unknown.html"
source_sha256: 0e2880d6563e052c0230c8e5ef93e230fe280abefac6613bb7e51a8fbd016d6e
---

# [SystemLanguage](SystemLanguage.md).Unknown

## Declaration

```csharp

```

### Description

Indicates that the operating system's language is unknown.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        //This checks if your computer's operating system is in an unknown language
        if (Application.systemLanguage == SystemLanguage.Unknown)
        {
            //Outputs into console that the system language is unknown
            Debug.Log("This system is in an unknown language. ");
        }
    }
}
```
