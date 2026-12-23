---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WWW-error.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WWW-error.html"
source_sha256: eb3c33da3bb90ec5872965b8a5c05db81a32a657833d79ef44fff875cd703f93
---

**Method group is Obsolete**

# [WWW](WWW.md).error

## Declaration

```csharp
Obsolete 

public string error;
```

### Description

Returns an error message if there was an error during the download (Read Only).

If there was no error, `error` will return `null` or an empty string (this is because some platforms don't allow nulls for string values). We recommend that you use String.IsNullOrEmpty to check for the presence of an error so that both cases are covered.  
  
If the object has not finished downloading the data, it will block until the download has finished.
Use isDone or `yield` to see if the data is available.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    // Make a request with an invalid url
    public string url = "invalid_url";
    IEnumerator Start()
    {
        using (WWW www = new WWW(url))
        {
            yield return www;
            if (!string.IsNullOrEmpty(www.error))
                Debug.Log(www.error);
        }
    }
}
```

In the example the URL is not valid so the error message will be "Couldn't resolve host".
