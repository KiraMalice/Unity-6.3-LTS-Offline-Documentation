---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Social.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Social.html"
source_sha256: 50bdd776689dc8d04e76c87ff54443b0d7e9bfb25f3cae346ff1b27e052353d6
---

**Method group is Obsolete**

# Social

class in
UnityEngine

/

Implemented in:[UnityEngine.GameCenterModule](UnityEngine.GameCenterModule.md)

## Declaration

```csharp
Obsolete
```

### Description

Generic access to the Social API.

Social.Active can be used to target a specific social platform implementation, but by default GameCenter is used on iOS. All other
platforms default to the Local implementation which can be used for testing.
See [Social API Reference Manual](../Manual/net-SocialAPI.md) for an overview.  
  
The Social class should always be used as an entry point. It contains
helper functions for accessing the current active implementation and always
uses the interfaces of the other Social API classes. This way it is easier
to use versions of the interfaces which have been extended beyond the generic API by the implementation.  
  
There are various classes associated with the Social API and all of these reside
in the UnityEngine.SocialPlatforms namespace. You need to import/use this namespace in order to use these classes.  
  
  
 Additional resources: SocialPlatforms.GameCenter.GameCenterPlatform.
