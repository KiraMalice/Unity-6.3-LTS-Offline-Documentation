---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemLanguage.Japanese.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemLanguage.Japanese.html"
source_sha256: 35937473c0bd798e8d45b8e3db47eefac8f63707fe4e5b44367b5a4488cc933b
---

# [SystemLanguage](SystemLanguage.md).Japanese

## Declaration

```csharp

```

### Description

Indicates that the operating system's language is Japanese.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        //This checks if your computer's operating system is in the Japanese language
        if (Application.systemLanguage == SystemLanguage.Japanese)
        {
            //Outputs into console that the system is Japanese
            Debug.Log("This system is in Japanese. ");
        }
    }
}
```
