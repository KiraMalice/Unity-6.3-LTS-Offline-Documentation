---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WWW-responseHeaders.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WWW-responseHeaders.html"
source_sha256: 215cdca2536deec8aa390e2ddc80f66b26e1510740390b384ebd81474d5f7cf7
---

**Method group is Obsolete**

# [WWW](WWW.md).responseHeaders

## Declaration

```csharp
Obsolete 

public Dictionary<string,string> responseHeaders;
```

### Description

Dictionary of headers returned by the request.

```csharp
using UnityEngine;
using System.Collections;
using System.Collections.Generic;

public class ExampleClass : MonoBehaviour
{
    public string url = "https://unity3d.com";
    IEnumerator Start()
    {
        using (WWW www = new WWW(url))
        {
            yield return www;

            if (www.responseHeaders.Count > 0)
            {
                foreach (KeyValuePair<string, string> entry in www.responseHeaders)
                {
                    Debug.Log(entry.Value + "=" + entry.Key);
                }
            }
        }
    }
}
```

Note when using these code examples you will want to set the WWW Security Emulation Host URL to "https://unity3d.com" in Editor Settings. Failure to do this may give you security exceptions.
