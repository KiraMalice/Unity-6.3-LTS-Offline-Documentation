---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.UnityWebRequest.EscapeURL.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.UnityWebRequest.EscapeURL.html"
source_sha256: e5bedf6849782c4131dae5804f07fb12ca31e74025de69c49d3fa31b3810b2c5
---

# [UnityWebRequest](Networking.UnityWebRequest.md).EscapeURL

## Declaration

```csharp
public static string EscapeURL(string s);
```

## Declaration

```csharp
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
See Also: [UnityWebRequest.UnEscapeURL](Networking.UnityWebRequest.UnEscapeURL.md).

```csharp
using UnityEngine;
using UnityEngine.Networking;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        string escName = UnityWebRequest.EscapeURL("Fish & Chips");
    }
}
```
