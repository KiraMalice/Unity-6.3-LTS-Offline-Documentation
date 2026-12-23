---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.AuthorInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.AuthorInfo.html"
source_sha256: 2c352a35c209e69f338295773a4a6dac13b32063eb7da490b3900291244a8413
---

# AuthorInfo

class in
UnityEditor.PackageManager

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp

```

### Description

Contains information about the author of a package, including their name, email, and URL.

**Notes:**

- Author information is included in the package's `package.json` file.
- Email and URL are optional fields and might be null.
- A package can have only one author, therefore, use contributors for additional credits.

```csharp
using System;
using UnityEngine;
using UnityEditor.PackageManager;
using UnityEditor.PackageManager.Requests;

[ExecuteInEditMode]
public class PackageAuthorInfoExample : MonoBehaviour
{
    ListRequest m_ListRequest;
    
    void Start()
    {
        Debug.Log("Listing packages and getting their author info...");
        m_ListRequest = Client.List();
    }

    void Update()
    {
        if (m_ListRequest != null && m_ListRequest.IsCompleted)
        {
            if (m_ListRequest.Status == StatusCode.Success)
            {
                foreach (var package in m_ListRequest.Result)
                {
                    if (package.author != null && 
                        (!string.IsNullOrWhiteSpace(package.author.name) 
                            || !string.IsNullOrWhiteSpace(package.author.email) 
                            || !string.IsNullOrWhiteSpace(package.author.url)
                            )
                        )
                    {
                        Debug.Log($"Package: {package.name}");
                        Debug.Log($"- Author: {package.author.name}");
                            
                        if (!string.IsNullOrEmpty(package.author.email))
                            Debug.Log($"- Email: {package.author.email}");
                                
                        if (!string.IsNullOrEmpty(package.author.url))
                            Debug.Log($"- Website: {package.author.url}");
                    }
                }
            }
            else
            {
                Debug.Log($"Package list request failed: {m_ListRequest.Error}");
            }
            m_ListRequest = null;
        }
    }
}
```

**Related information**

- [PackageInfo](PackageManager.PackageInfo.md)
- [Client.List](PackageManager.Client.List.md)
- [Package Manifest](../Manual/upm-manifestPkg.md)

### Properties

| Property | Description |
| --- | --- |
| [email](PackageManager.AuthorInfo-email.md) | The email address of the author (optional). |
| [name](PackageManager.AuthorInfo-name.md) | The name of the author. |
| [url](PackageManager.AuthorInfo-url.md) | The url address of the author (optional). |
