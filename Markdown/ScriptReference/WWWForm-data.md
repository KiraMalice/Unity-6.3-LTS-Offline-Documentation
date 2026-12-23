---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WWWForm-data.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WWWForm-data.html"
source_sha256: 3c1bbc0f147c7c7aaa09fb587e4708ff1ccec47469461273b4e5617bd40560f1
---

# [WWWForm](WWWForm.md).data

## Declaration

```csharp
public byte[] data;
```

### Description

(Read Only) The raw data to pass as the POST request body when sending the form.

Usually, you just pass the WWWForm object directly to the WWW constructor, but you will
need this variable if you want to change the request headers sent to the web server.  
  
Additional resources: [headers](WWWForm-headers.md) variable.

```csharp
using UnityEngine;
using System.Collections;
using System.Collections.Generic;

public class ExampleClass : MonoBehaviour
{
    IEnumerator Start()
    {
        WWWForm form = new WWWForm();
        form.AddField( "name", "value" );
        Dictionary<string, string> headers = form.headers;
        byte[] rawData = form.data;
        string url = "www.myurl.com";

        // Add a custom header to the request.
        // In this case a basic authentication to access a password protected resource.
        headers["Authorization"] = "Basic " + System.Convert.ToBase64String(
            System.Text.Encoding.ASCII.GetBytes("username:password"));

        // Post a request to an URL with our custom headers
        using (WWW www = new WWW(url, rawData, headers))
        {
            yield return www;
            //.. process results from WWW request here...
        }
    }
}
```
