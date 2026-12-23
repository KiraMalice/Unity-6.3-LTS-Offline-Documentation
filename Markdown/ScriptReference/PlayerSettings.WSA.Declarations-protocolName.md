---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.WSA.Declarations-protocolName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.WSA.Declarations-protocolName.html"
source_sha256: ea55cc5fa75f39a3ec09ade80021dcbe11843c8e5a71cb52b827b97335e66cdf
---

# [PlayerSettings.WSA.Declarations](PlayerSettings.WSA.Declarations.md).protocolName

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static string protocolName;
```

### Description

A URI scheme to register the application as a default handler for.

Windows uses URI schemes to launch the application when the user clicks hyperlinks that match the URI scheme.   
If you register the application as a URI scheme handler, then it also [handles URI activation events](https://docs.microsoft.com/en-us/windows/uwp/launch-resume/handle-uri-activation#step-3-handle-the-activated-event).  
In the Editor, Unity displays this under **File and Protocol Associations** in [UWP Player Settings](../Manual/class-PlayerSettingsWSA.md). For information on Windows URI activation, see [Microsoft's documentation](https://docs.microsoft.com/en-us/windows/uwp/launch-resume/launch-app-with-uri).
