---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.Provider-requiresNetwork.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.Provider-requiresNetwork.html"
source_sha256: ff15949c5751454924c4daa526bfee1e3ce48d98116b9356b5d35b647f339967
---

# [Provider](VersionControl.Provider.md).requiresNetwork

## Declaration

```csharp
public static bool requiresNetwork;
```

### Description

This is true if a network connection is required by the currently selected version control plugin to perform any action.

E.g. before doing anything using Perforce you need to checkout the asset, in order to do that a connection to the server is required where as subversion does not require access to the server to do changes to an asset.
