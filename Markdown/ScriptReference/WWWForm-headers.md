---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WWWForm-headers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WWWForm-headers.html"
source_sha256: ab7b3790de398ee8ba0dda09900f9837e7b3afbd0e9f25f913c53a0eecbba8c8
---

# [WWWForm](WWWForm.md).headers

## Declaration

```csharp
public Dictionary<string,string> headers;
```

### Description

(Read Only) Returns the correct request headers for posting the form using the WWW class.

This field only contains one header, /"Content-Type"/,
which is set to the correct mime type for the form: "`application/x-www-form-urlencoded`" for normal
forms and "`multipart/form-data`" for forms containing data added using [AddBinaryData](WWWForm.AddBinaryData.md).

```csharp
using System.Collections;
using System.Collections.Generic;
using UnityEngine;

public class Example : MonoBehaviour {

    IEnumerator Start () {
        Dictionary<string, string> headers = new Dictionary<string,string>();
        headers.Add("header-name", "header content");
        WWW www = new WWW("https://example.com", null, headers);
        yield return www;
        Debug.Log (www.text);
    }

}
```
