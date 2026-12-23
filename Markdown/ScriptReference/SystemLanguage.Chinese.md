---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemLanguage.Chinese.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemLanguage.Chinese.html"
source_sha256: 499e9d7cc0ccf2fe9ef9aadb0e794b0d8e51b9a447ed723ebc9ad0c90a509c04
---

# [SystemLanguage](SystemLanguage.md).Chinese

## Declaration

```csharp

```

### Description

Indicates that the operating system's language is Chinese.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        //This checks if your computer's operating system is in the Chinese language
        if (Application.systemLanguage == SystemLanguage.Chinese)
        {
            //Outputs into console that the system is in Chinese
            Debug.Log("This system is in Chinese. ");
        }
    }
}
```
