---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Social-localUser.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Social-localUser.html"
source_sha256: 8cd70e9ab89ba571f83714b59d7fa70ac2764644e4c1e6f9b7107731c23e083d
---

**Method group is Obsolete**

# [Social](Social.md).localUser

## Declaration

```csharp
Obsolete 

public static ILocalUser localUser;
```

### Description

The local user (potentially not logged in).

Until the user logs in or authenticates themself, the profile data will be invalid and no other Social API functionality will work.

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    void Start()
    {
        Social.localUser.Authenticate(success => {
            if (success)
            {
                Debug.Log("Authentication successful");
                string userInfo = "Username: " + Social.localUser.userName +
                    "\nUser ID: " + Social.localUser.id +
                    "\nIsUnderage: " + Social.localUser.underage;
                Debug.Log(userInfo);
            }
            else
                Debug.Log("Authentication failed");
        });
    }
}
```
