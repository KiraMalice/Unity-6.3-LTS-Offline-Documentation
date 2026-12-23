---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemLanguage.Indonesian.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemLanguage.Indonesian.html"
source_sha256: 6f6ad3f2e21b80946ee273a0e6cc3d7c532f9fae23b2eeb30f99477d5c1cce6d
---

# [SystemLanguage](SystemLanguage.md).Indonesian

## Declaration

```csharp

```

### Description

Indicates that the operating system's language is Indonesian.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        //This checks if your computer's operating system is in the Indonesian language
        if (Application.systemLanguage == SystemLanguage.Indonesian)
        {
            //Outputs into console that the system is Indonesian
            Debug.Log("This system is in Indonesian.");
        }
    }
}
```
