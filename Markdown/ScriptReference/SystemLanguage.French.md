---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemLanguage.French.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemLanguage.French.html"
source_sha256: e822afad29277c8aa145db9615649b2f76b3e0369ef9d5f09aa7e8eb3a3836a0
---

# [SystemLanguage](SystemLanguage.md).French

## Declaration

```csharp

```

### Description

Indicates that the operating system's language is French.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        //This checks if your computer's operating system is in the French language
        if (Application.systemLanguage == SystemLanguage.French)
        {
            //Outputs into console that the system is French
            Debug.Log("This system is in French.");
        }
    }
}
```
