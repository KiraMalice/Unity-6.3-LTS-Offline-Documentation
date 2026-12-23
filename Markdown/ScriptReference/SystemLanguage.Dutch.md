---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemLanguage.Dutch.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemLanguage.Dutch.html"
source_sha256: 12433943172a4527b534948419ef93ad78ab3d6df6a0ff497b646832fbbd30ac
---

# [SystemLanguage](SystemLanguage.md).Dutch

## Declaration

```csharp

```

### Description

Indicates that the operating system's language is Dutch.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        //This checks if your computer's operating system is in the Dutch language
        if (Application.systemLanguage == SystemLanguage.Dutch)
        {
            //Outputs into console that the system is in Dutch
            Debug.Log("This system is in Dutch. ");
        }
    }
}
```
