---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SocialPlatforms.ILocalUser.Authenticate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SocialPlatforms.ILocalUser.Authenticate.html"
source_sha256: 77bcf9412dc9ed908421606398980eed736be0b6fc64d91097793cd735e6418f
---

**Method group is Obsolete**

# [ILocalUser](SocialPlatforms.ILocalUser.md).Authenticate

## Declaration

```csharp
Obsolete 


public void Authenticate(Action<bool> callback);
```

## Declaration

```csharp
Obsolete 


public void Authenticate(Action<bool,string> callback);
```

### Parameters

| Parameter | Description |
| --- | --- |
| callback | Callback that is called whenever the authentication operation is finished. The first parameter is a Boolean identifying whether the authentication operation was successful. The optional second argument contains a string identifying any errors (if available) if the operation was unsuccessful. |

### Description

Authenticate the local user to the current active Social API implementation and fetch his profile data.

This should be done before any other calls into the API. Depending on the platform, this might trigger a potentially blocking dialog for providing login details.  
  
On certain platforms (including but not limited to iOS and tvOS), the callback is only invoked on the first call to Authenticate(). Subsequent calls to Authenticate() on such platforms results in no callback being triggered. This can occur if, for example, the user or the OS cancels the authentication operation before it has completed. Please ensure you test for this situation.

```csharp
using UnityEngine;
using UnityEngine.SocialPlatforms;
using System.Collections;

public class Example : MonoBehaviour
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
