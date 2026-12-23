---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorSettings-webSecurityEmulationEnabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorSettings-webSecurityEmulationEnabled.html"
source_sha256: 3cc758104f19f0b0b3fe4b7a5fbc0ee3cc4a143a8e449ef330c6c7c7a775b2ff
---

**Method group is Obsolete**

# [EditorSettings](EditorSettings.md).webSecurityEmulationEnabled

## Declaration

```csharp
Obsolete 

public static bool webSecurityEmulationEnabled;
```

### Description

Determines if the Unity Editor emulates the networking security restrictions of the web player.

The emulation feature is turned on when this setting is enabled, and the active buildtarget is the webplayer. A downside of having it disabled
is that the networking security restrictions also apply to the entire editor, which make certain tools that require opening listening sockets to no longer
work. Only enable this if you actually want to work on your application's networking behaviour for the webplayer environment.  
  
Note that WebPlayer is not supported from 5.4 and onwards.
