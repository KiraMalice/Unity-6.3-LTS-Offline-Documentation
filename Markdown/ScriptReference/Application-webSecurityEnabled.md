---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Application-webSecurityEnabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Application-webSecurityEnabled.html"
source_sha256: 5125391d651ec6599dc910aa6a5af0e059ef51b57fb0bfa6f635c3553a1282e1
---

**Removed**

# [Application](Application.md).webSecurityEnabled

## Declaration

```csharp
Obsolete 

public static bool webSecurityEnabled;
```

### Description

Indicates whether Unity's Web Player security model is enabled.

In the Web Player, this always return true.
In the Unity Editor, it will return true if the web security emulation is enabled (Menu->Edit->Project Settings->Editor) and false if the emulation is disabled.
On all other platforms, this returns false.  
  
This property is read-only. You can use EditorSettings.webSecurityEmulationEnabled to set this setting in the Editor environment.  
  
**Note:** The Web Player is obsolete.
