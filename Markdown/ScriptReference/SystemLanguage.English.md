---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemLanguage.English.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemLanguage.English.html"
source_sha256: 6f8199089326065f2b955a937501221fcec934644c5f7cf6a9a02fc3d48fb70f
---

# [SystemLanguage](SystemLanguage.md).English

## Declaration

```csharp

```

### Description

Indicates that the operating system's language is English.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        //This checks if your computer's operating system is in the English language
        if (Application.systemLanguage == SystemLanguage.English)
        {
            //Outputs into console that the system is English
            Debug.Log("This system is in English.");
        }
    }
}
```
