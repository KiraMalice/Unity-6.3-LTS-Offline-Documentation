---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SocialPlatforms.ILocalUser.LoadFriends.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SocialPlatforms.ILocalUser.LoadFriends.html"
source_sha256: 2e866af23a53c1530a14a18d45c6b0148ae49f2c24de5ec35db4d384486ecf10
---

**Method group is Obsolete**

# [ILocalUser](SocialPlatforms.ILocalUser.md).LoadFriends

## Declaration

```csharp
Obsolete 


public void LoadFriends(Action<bool> callback);
```

### Description

Fetches the friends list of the logged in user. The friends list on the [Social.localUser](ISocialPlatform.localUser.md) instance is populated if this call succeeds.

```csharp
using UnityEngine;
using UnityEngine.SocialPlatforms;
using System.Collections;

public class Example : MonoBehaviour
{
    void Start()
    {
        Social.localUser.LoadFriends(success => {
            Debug.Log(success ? "Loaded " + Social.localUser.friends.Length + " friends" : "Loading friends failed");
        });
    }
}
```
