---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WWW.UnEscapeURL.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WWW.UnEscapeURL.html"
source_sha256: 0b70e52d92f387dfbd2d96d94d19f540792c779191df453ba0698ce019fd8a2d
---

**Method group is Obsolete**

# [WWW](WWW.md).UnEscapeURL

## Declaration

```csharp
Obsolete 


public static string UnEscapeURL(string s);
```

## Declaration

```csharp
Obsolete 


public static string UnEscapeURL(string s,
Encoding e);
```

### Parameters

| Parameter | Description |
| --- | --- |
| s | A string containing escaped characters. |
| e | The text encoding to use. |

### Description

Converts URL-friendly escape sequences back to normal text.

Certain text characters have special meanings when present in URLs. If you need to include those characters in URL parameters then you must represent them with escape sequences. This function takes a string containing these escape sequences and converts them back to normal text.

```csharp
using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        // Plain name is "Fish & Chips".
        var plainName = WWW.UnEscapeURL("Fish+%26+Chips");
    }
}
```

Additional resources: EscapeURL.
