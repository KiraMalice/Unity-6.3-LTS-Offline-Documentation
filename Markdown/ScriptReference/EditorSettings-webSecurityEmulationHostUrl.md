---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorSettings-webSecurityEmulationHostUrl.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorSettings-webSecurityEmulationHostUrl.html"
source_sha256: 6ec290e6af2516eda4dd8e41044d5e905ee82d4f7f654a59e490ebcddaf2edfc
---

**Method group is Obsolete**

# [EditorSettings](EditorSettings.md).webSecurityEmulationHostUrl

## Declaration

```csharp
Obsolete 

public static string webSecurityEmulationHostUrl;
```

### Description

The url the web security emulation feature will pretend your game is hosted at.

The web security emulation feature will pretend that your game is hosted somewhere.
The location of the hosted file matters, because that indicates wether or not certain WWW requests need to be authorized trough a crossdomain.xml file or not.  
  
Note that WebPlayer is not supported from 5.4 and onwards.
