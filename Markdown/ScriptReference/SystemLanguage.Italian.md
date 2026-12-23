---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemLanguage.Italian.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemLanguage.Italian.html"
source_sha256: 0fa7c00d952e161c9b78c3ac69c35c0f24b9203e60a0819d0045b1082a7bd13e
---

# [SystemLanguage](SystemLanguage.md).Italian

## Declaration

```csharp

```

### Description

Indicates that the operating system's language is Italian.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        //This checks if your computer's operating system is in the Italian language
        if (Application.systemLanguage == SystemLanguage.Italian)
        {
            //Outputs into console that the system is Italian
            Debug.Log("This system is in Italian. ");
        }
    }
}
```
