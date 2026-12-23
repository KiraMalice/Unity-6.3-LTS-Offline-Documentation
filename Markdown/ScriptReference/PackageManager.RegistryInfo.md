---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.RegistryInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.RegistryInfo.html"
source_sha256: 315fa390225988b74bc5fc884b1a476fc21b610854704af3141d9e9597601a5c
---

# RegistryInfo

class in
UnityEditor.PackageManager

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp

```

### Description

Contains information about the package registry from which a package was installed, including the registry name and URL.

- You can get a `RegistryInfo` instance from the `registry` property of a [PackageInfo](PackageManager.PackageInfo.md) object.
- Each package in your project tracks which registry it came from.
- Custom scoped registries can be configured in your project settings.
- The default Unity registry cannot be removed or modified.

```csharp
using System;
using UnityEngine;
using UnityEditor.PackageManager;
using UnityEditor.PackageManager.Requests;

[ExecuteInEditMode]
public class RegistryInfoExample : MonoBehaviour
{
    ListRequest m_ListRequest;
    
    void Start()
    {
        Debug.Log("Listing packages and getting their registry info...");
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
                    Debug.Log($"Registry info for {package.name}:\n" +
                        $"- Registry name: {package.registry.name}\n" +
                        $"- Registry URL: {package.registry.url}\n" +
                        $"- Is default registry: {package.registry.isDefault}");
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
- [Scoped Registry Configuration](../Manual/upm-scoped.md)

### Properties

| Property | Description |
| --- | --- |
| [isDefault](PackageManager.RegistryInfo-isDefault.md) | Whether this is the default, Unity registry or one of the scoped registries configured in the project manifest. |
| [name](PackageManager.RegistryInfo-name.md) | The registry name. |
| [url](PackageManager.RegistryInfo-url.md) | The registry URL. |
