---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WWW.EscapeURL.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WWW.EscapeURL.html"
source_sha256: d4d6ab7f01c5733dc52025cbd3fc254dcef6ee37e30b5604ae3e7535b98face1
---

**Method group is Obsolete**

# [WWW](WWW.md).EscapeURL

## Declaration

```csharp
Obsolete 


public static string EscapeURL(string s);
```

## Declaration

```csharp
Obsolete 


public static string EscapeURL(string s,
Encoding e);
```

### Parameters

| Parameter | Description |
| --- | --- |
| s | A string with characters to be escaped. |
| e | The text encoding to use. |

### Description

Escapes characters in a string to ensure they are URL-friendly.

Certain text characters have special meanings when present in URLs. If you need to include those characters in URL parameters then you must represent them with escape sequences. It is recommended that you use this function on any text supplied by a user before passing the text as a URL parameter. This will ensure that a malicious user can't manipulate the contents of the URL to attack the webserver.

```csharp
using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        // Escaped name is "Fish+%26+Chips".
        var escName = WWW.EscapeURL("Fish & Chips");
    }
}
```

Additional resources: UnEscapeURL.
